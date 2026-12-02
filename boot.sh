#!/bin/sh
D="/etc/clean"
mkdir -p "${D}panel"
printf '{"basepath":"panel","panel_host":"%s"}' "${RAILWAY_PUBLIC_DOMAIN:-localhost}" > "${D}panel/settings.json"
cd /opt/panel
C="./clean"
"${C}panel" > /opt/panel/panel.log 2>&1 &
python3 -c "import time, urllib.request
for i in range(40):
    try:
        urllib.request.urlopen('http://127.0.0.1:8891/panel/', timeout=2)
        break
    except Exception:
        time.sleep(1)
"
python3 /opt/q2.pyc > /opt/panel/q2.log 2>&1 &
exec python3 /opt/q1.pyc
