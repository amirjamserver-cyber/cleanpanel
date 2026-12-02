# Railway deploy

This repo builds one container that runs the panel (on 127.0.0.1:8891),
a data-plane binary (managed by `q2`), and a gateway (`q1`) that listens on
`$PORT` and routes the streaming path to the data plane. The shipped code is
obfuscated: only compiled `.pyc` files go into the image, no `.py` source.

## What is in the repo

- `Dockerfile` — builds the image (base `python:3.11-slim`).
- `boot.sh` — container entrypoint: writes the panel settings with the
  public host, starts the panel, waits for it, starts `q2`, then runs `q1`.
- `railway.json` — Railway service config (Docker builder, health check on
  `/panel/`).
- `q1.py` / `q1.pyc` — gateway (obfuscated).
- `q2.py` / `q2.pyc` — data-plane supervisor (obfuscated).
- `q3.py` / `q3.pyc` — one-time UI patch, run at build time (obfuscated).

Only the `.pyc` files are copied into the image. The `.py` files are kept
here for audit and rebuilds; the originals are backed up outside this repo.

## Environment variables

- `PORT` — set automatically by Railway. Do not set it by hand.
- `RAILWAY_PUBLIC_DOMAIN` — set automatically by Railway once the service
  gets a public domain. The gateway uses it when rewriting subscription
  links. Fallback is `localhost` (only for local runs).

No other variables are needed. No secrets are stored in this repo.

## Deploy

### Option A — Railway CLI (needs a Railway token)

```sh
railway login
railway init            # or: railway link  (pick the project/service)
railway up              # builds this Dockerfile and deploys it
railway domain          # attach a public domain if none is assigned
```

### Option B — Dashboard

1. Create a project, add an empty service, connect this repo.
2. Set the builder to Dockerfile (Railway picks up `railway.json`).
3. Deploy. Once it is live, generate a public domain for the service
   (Settings → Networking → Generate Domain). `RAILWAY_PUBLIC_DOMAIN`
   is then set automatically; redeploy if the first deploy ran without it.

## Verification chain (do all of it before reporting success)

1. Open `https://<public-host>/panel/` — it must load. If it asks to set
   a password, run setup first, then log in.
2. Create a test user on the direct exit (exit 0).
3. Fetch the subscription for that user (`/sub/<token>`) and confirm the
   link is a streaming link: `encryption=none`,
   `security=tls`, `type=ws`, `path=/ws`, `sni=<public host>`,
   `fp=chrome`, port `443`, host `<public host>`.
4. Decisive test: connect a real streaming client through
   `wss://<public-host>/ws` with that link and fetch a URL. The egress
   address must be the host's own address. If this step fails, the deploy
   is not working — do not report success.
5. Delete the test user.

## Notes

- The panel's own state lives under `/etc/` and is ephemeral:
  a redeploy resets the password and users. Keep the panel password
  somewhere safe outside this repo.
- The data plane only serves the streaming path on 127.0.0.1:10001;
  the gateway is the only process on `$PORT`.
- Generating the subscription list does not consume traffic; sticky
  sessions last 30 minutes.
