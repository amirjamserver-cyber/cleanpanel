"""Reverse proxy for CleanPanel on Render (raw-socket server).

Listens on 0.0.0.0:$PORT and routes by path:
  /ws/*        -> Xray (127.0.0.1:10001), raw TCP relay (WebSocket upgrade)
  everything else -> panel (127.0.0.1:8891), HTTP proxy with link rewrite

It rewrites the panel's VLESS-Reality links into REN-style VLESS-WS links
in the responses it forwards (sub page HTML + API JSON), so the subscription
link a user copies actually connects through Render:
  vless://{uuid}@{HOST}:443?encryption=none&security=tls&type=ws
  &host={HOST}&path=/ws&sni={HOST}&fp=chrome#{remark}

Raw sockets (not BaseHTTPRequestHandler) so a /ws connection can be hijacked
into a bidirectional byte relay after the WebSocket handshake.
"""
import http.client
import os
import re
import socket
import threading

PANEL_HOST = "127.0.0.1"
PANEL_PORT = 8891
XRAY_HOST = "127.0.0.1"
XRAY_PORT = 10001

RENDER_HOST = os.environ.get("RENDER_EXTERNAL_HOSTNAME") or "cleanpanel.onrender.com"

VLESS_RE = re.compile(
    r"vless://([0-9a-fA-F-]{36})@[^:/?#\s]+(?::\d+)?\?"
    r"[^\"'\s<>]*?security=reality[^\"'\s<>]*?"
    r"#([^\"'\s<>]*)"
)


def rewrite_vless_links(text):
    def repl(m):
        uuid = m.group(1)
        remark = m.group(2)
        return (
            f"vless://{uuid}@{RENDER_HOST}:443"
            f"?encryption=none&security=tls&type=ws"
            f"&host={RENDER_HOST}&path=/ws&sni={RENDER_HOST}&fp=chrome"
            f"#{remark}"
        )
    return VLESS_RE.sub(repl, text)


def relay(src, dst):
    try:
        while True:
            data = src.recv(65536)
            if not data:
                break
            dst.sendall(data)
    except Exception:
        pass
    finally:
        try:
            dst.shutdown(socket.SHUT_WR)
        except Exception:
            pass


def read_head(sock, buf):
    """Read until end of HTTP head (\\r\\n\\r\\n). Returns (head_bytes, rest)."""
    data = buf
    sock.settimeout(30)
    while b"\r\n\r\n" not in data:
        chunk = sock.recv(65536)
        if not chunk:
            return None, b""
        data += chunk
        if len(data) > 65536:
            return None, b""
    head, _, rest = data.partition(b"\r\n\r\n")
    return head + b"\r\n\r\n", rest


def handle_ws(client_sock, head, rest):
    try:
        upstream = socket.create_connection((XRAY_HOST, XRAY_PORT), timeout=30)
    except Exception as e:
        body = ("xray unavailable: %s" % e).encode()
        try:
            client_sock.sendall(
                b"HTTP/1.1 502 Bad Gateway\r\nContent-Type: text/plain\r\n"
                b"Content-Length: " + str(len(body)).encode() + b"\r\n\r\n" + body
            )
        except Exception:
            pass
        return
    try:
        upstream.sendall(head)
        if rest:
            upstream.sendall(rest)
        t1 = threading.Thread(target=relay, args=(client_sock, upstream), daemon=True)
        t2 = threading.Thread(target=relay, args=(upstream, client_sock), daemon=True)
        t1.start()
        t2.start()
        t1.join()
        t2.join()
    except Exception:
        pass
    finally:
        for s in (client_sock, upstream):
            try:
                s.close()
            except Exception:
                pass


def handle_panel(client_sock, method, path, headers, body):
    conn = http.client.HTTPConnection(PANEL_HOST, PANEL_PORT, timeout=60)
    try:
        fwd = {k: v for k, v in headers.items() if k.lower() != "host"}
        conn.request(method, path, body=body if body else None, headers=fwd)
        resp = conn.getresponse()
        data = resp.read()
        ctype = (resp.getheader("Content-Type") or "").lower()
        if ("text/" in ctype or "json" in ctype or "javascript" in ctype) and data:
            try:
                text = data.decode("utf-8")
                new = rewrite_vless_links(text)
                if new != text:
                    data = new.encode("utf-8")
            except Exception:
                pass
        out = [("HTTP/1.1 %d %s\r\n" % (resp.status, resp.reason)).encode()]
        for k, v in resp.getheaders():
            if k.lower() in ("connection", "transfer-encoding", "content-length"):
                continue
            out.append(("%s: %s\r\n" % (k, v)).encode())
        out.append(("Content-Length: %d\r\n" % len(data)).encode())
        out.append(b"Connection: close\r\n\r\n")
        if method != "HEAD":
            out.append(data)
        client_sock.sendall(b"".join(out))
    except Exception as e:
        try:
            body = ("proxy error: %s" % e).encode()
            client_sock.sendall(
                b"HTTP/1.1 502 Bad Gateway\r\nContent-Type: text/plain\r\n"
                b"Content-Length: " + str(len(body)).encode()
                + b"\r\nConnection: close\r\n\r\n" + body
            )
        except Exception:
            pass
    finally:
        conn.close()


def handle_conn(client_sock):
    try:
        head, rest = read_head(client_sock, b"")
        if head is None:
            return
        lines = head.decode("iso-8859-1").split("\r\n")
        req_line = lines[0].split(" ")
        if len(req_line) < 2:
            return
        method, raw_path = req_line[0], req_line[1]
        path = raw_path.split("?", 1)[0]
        headers = {}
        for line in lines[1:]:
            if ": " in line:
                k, v = line.split(": ", 1)
                headers[k] = v
        if path == "/ws" or path.startswith("/ws/"):
            handle_ws(client_sock, head, rest)
            return
        # Panel request: read body if Content-Length present
        length = int(headers.get("Content-Length", "0") or 0)
        body = rest
        while len(body) < length:
            chunk = client_sock.recv(min(65536, length - len(body)))
            if not chunk:
                break
            body += chunk
        handle_panel(client_sock, method, raw_path, headers, body[:length])
    except Exception:
        pass
    finally:
        try:
            client_sock.close()
        except Exception:
            pass


def main():
    port = int(os.environ.get("PORT", "10000"))
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("0.0.0.0", port))
    srv.listen(128)
    print(f"[proxy] listening on 0.0.0.0:{port}, render host={RENDER_HOST}", flush=True)
    while True:
        try:
            client_sock, _ = srv.accept()
        except Exception:
            continue
        threading.Thread(target=handle_conn, args=(client_sock,), daemon=True).start()


if __name__ == "__main__":
    main()
