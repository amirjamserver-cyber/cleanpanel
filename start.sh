#!/bin/sh
echo "start.sh: starting cleanpanel..."
cd /opt/panel
./cleanpanel > /opt/panel/panel.log 2>&1 &
echo "start.sh: cleanpanel pid $! - waiting for panel..."
python3 -c "import time, urllib.request
for i in range(40):
    try:
        urllib.request.urlopen('http://127.0.0.1:8891/panel/', timeout=2)
        print('start.sh: panel is up', flush=True)
        break
    except Exception as e:
        time.sleep(1)
else:
    print('start.sh: panel did not come up, panel.log:', flush=True)
"
tail -20 /opt/panel/panel.log 2>/dev/null || true
echo "start.sh: starting xray-sync..."
python3 /opt/xray-sync.py > /opt/panel/xray-sync.log 2>&1 &
echo "start.sh: starting proxy on PORT=$PORT"
exec python3 /opt/proxy.py
