#!/usr/bin/env python3
"""Xray supervisor for CleanPanel on Render.

The panel writes /etc/cleanpanel/xray.json with VLESS-Reality inbounds on
random high ports. Render only exposes $PORT via HTTP(S), so a raw TCP
Reality inbound can never be reached. This supervisor watches the panel's
xray.json and builds a render config that adds one extra inbound:
VLESS over WebSocket on 127.0.0.1:10001, with the SAME clients the panel
manages. The reverse proxy forwards /ws/* to this port, so clients connect
via wss://<render-host>/ws/<uuid> (REN-style).

It keeps the panel's original inbounds untouched (harmless; the panel's own
checks still see them) and only ADDS the WS inbound + a routing rule.
"""
import copy
import json
import os
import signal
import subprocess
import sys
import time

PANEL_CFG = "/etc/cleanpanel/xray.json"
RENDER_CFG = "/etc/cleanpanel/xray-render.json"
XRAY_BIN = "/usr/local/bin/xray"
WS_PORT = 10001
WS_PATH = "/ws"
POLL_S = 2


def log(msg):
    print(f"[xray-sync] {msg}", flush=True)


def collect_clients(cfg):
    """Collect all VLESS clients from exit-* inbounds."""
    clients = []
    seen = set()
    for ib in cfg.get("inbounds", []):
        tag = ib.get("tag", "")
        if not tag.startswith("exit-"):
            continue
        if ib.get("protocol") != "vless":
            continue
        for c in ib.get("settings", {}).get("clients", []):
            cid = c.get("id")
            if cid and cid not in seen:
                seen.add(cid)
                clients.append({"id": cid, "email": c.get("email", cid), "flow": ""})
    return clients


def build_render_cfg(panel_cfg):
    cfg = copy.deepcopy(panel_cfg)
    clients = collect_clients(panel_cfg)
    # Remove any stale ws-render inbound from a previous build
    cfg["inbounds"] = [i for i in cfg.get("inbounds", []) if i.get("tag") != "ws-render"]
    ws_inbound = {
        "tag": "ws-render",
        "listen": "127.0.0.1",
        "port": WS_PORT,
        "protocol": "vless",
        "settings": {"clients": clients, "decryption": "none"},
        "streamSettings": {
            "network": "ws",
            "wsSettings": {"path": WS_PATH},
        },
        "sniffing": {"enabled": True, "destOverride": ["http", "tls"]},
    }
    cfg.setdefault("inbounds", []).append(ws_inbound)
    # Routing: ws-render -> direct (keep panel rules, drop stale ws-render rule)
    routing = cfg.setdefault("routing", {})
    rules = [r for r in routing.get("rules", []) if "ws-render" not in r.get("inboundTag", [])]
    rules.append({"type": "field", "inboundTag": ["ws-render"], "outboundTag": "direct"})
    routing["rules"] = rules
    return cfg, len(clients)


def xray_test(cfg_path):
    r = subprocess.run([XRAY_BIN, "test", "-config", cfg_path],
                       capture_output=True, text=True, timeout=30)
    return r.returncode == 0, (r.stdout + r.stderr).strip()[-500:]


def kill_xray():
    """Kill any running xray process and wait for its ports to free."""
    try:
        subprocess.run(["pkill", "-x", "xray"], capture_output=True, timeout=10)
    except Exception:
        pass
    for _ in range(20):
        r = subprocess.run(["pgrep", "-x", "xray"], capture_output=True, timeout=10)
        if r.returncode != 0:
            return
        time.sleep(0.5)


def start_xray():
    log(f"starting xray with {RENDER_CFG}")
    # Detach so it survives; stdout/stderr go to our log via a file
    with open("/opt/panel/xray.log", "ab") as lf:
        subprocess.Popen([XRAY_BIN, "run", "-config", RENDER_CFG],
                         stdout=lf, stderr=subprocess.STDOUT,
                         start_new_session=True)
    time.sleep(2)
    r = subprocess.run(["pgrep", "-x", "xray"], capture_output=True, timeout=10)
    if r.returncode == 0:
        log("xray running (pid %s)" % r.stdout.decode().strip().split()[0])
        return True
    log("ERROR: xray did not start; tail of xray.log:")
    try:
        out = subprocess.run(["tail", "-20", "/opt/panel/xray.log"],
                             capture_output=True, text=True, timeout=10)
        log(out.stdout)
    except Exception:
        pass
    return False


def sync_once():
    """Read panel config, build + validate render config, restart xray. Returns (ok, nclients)."""
    try:
        with open(PANEL_CFG, "r", encoding="utf-8") as f:
            panel_cfg = json.load(f)
    except FileNotFoundError:
        return False, 0
    except Exception as e:
        log(f"cannot read {PANEL_CFG}: {e}")
        return False, 0
    render_cfg, nclients = build_render_cfg(panel_cfg)
    with open(RENDER_CFG, "w", encoding="utf-8") as f:
        json.dump(render_cfg, f, indent=1)
    ok, msg = xray_test(RENDER_CFG)
    if not ok:
        log(f"ERROR: xray test failed: {msg}")
        return False, nclients
    log(f"render config OK ({nclients} client(s)), restarting xray")
    kill_xray()
    start_xray()
    return True, nclients


def main():
    log("xray-sync starting; watching %s" % PANEL_CFG)
    last_mtime = None
    last_clients_sig = None
    while True:
        try:
            mtime = os.path.getmtime(PANEL_CFG)
        except OSError:
            mtime = None
        if mtime is not None and mtime != last_mtime:
            last_mtime = mtime
            ok, nclients = sync_once()
            if ok:
                last_clients_sig = nclients
            else:
                # Retry shortly (panel may be mid-write)
                time.sleep(1)
                last_mtime = None
        # Also re-sync if the xray process died
        r = subprocess.run(["pgrep", "-x", "xray"], capture_output=True, timeout=10)
        if r.returncode != 0 and mtime is not None:
            log("xray not running; re-syncing")
            last_mtime = None
        time.sleep(POLL_S)


if __name__ == "__main__":
    main()
