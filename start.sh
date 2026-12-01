#!/bin/sh
set -e
cd /opt/panel && ./cleanpanel > /tmp/panel.log 2>&1 &
python3 -c "import time, urllib.request
for i in range(40):
    try:
        urllib.request.urlopen('http://127.0.0.1:8891/panel/', timeout=2)
        break
    except Exception:
        time.sleep(1)
"
exec python3 /tmp/proxy.py
