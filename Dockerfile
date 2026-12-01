FROM python:3.11-slim

# Download the exact CleanPanel dist zip and unpack it
RUN apt-get update && apt-get install -y curl unzip procps && rm -rf /var/lib/apt/lists/* \
    && curl -fsSL -o /tmp/panel.tar.gz "https://muse.ai/files/1332607596605839/1984325672534308/znp4t726c67rsbw4acrshzmm/cleanpanel-dist__3_.tar_5_rhk7.gz" \
    && mkdir -p /opt/panel && tar xzf /tmp/panel.tar.gz -C /tmp \
    && cp -r /tmp/cleanpanel-dist/app/* /opt/panel/ \
    && chmod +x /opt/panel/cleanpanel \
    && rm -rf /tmp/panel.tar.gz /tmp/cleanpanel-dist

# Install Xray (same version install.sh pins) — the panel's data plane.
# The dist zip ships no xray/sing-box binary; without this, configs generate
# but nothing listens on the VLESS inbound.
RUN curl -fsSL -o /tmp/xray.zip "https://github.com/XTLS/Xray-core/releases/download/v26.11.9/Xray-linux-64.zip" \
    && unzip -o /tmp/xray.zip -d /tmp/xray \
    && install -m 755 /tmp/xray/xray /usr/local/bin/xray \
    && rm -rf /tmp/xray.zip /tmp/xray \
    && xray version

# Fixed panel basepath so the URL is known, and public host so generated
# links use the Render hostname instead of localhost.
RUN mkdir -p /etc/cleanpanel && printf '{"basepath":"panel","panel_host":"cleanpanel.onrender.com"}' > /etc/cleanpanel/settings.json

COPY proxy.py /opt/proxy.py
COPY start.sh /opt/start.sh
COPY patch_app.py /opt/patch_app.py
COPY xray-sync.py /opt/xray-sync.py
RUN chmod +x /opt/start.sh /opt/xray-sync.py \
    && python3 /opt/patch_app.py

CMD ["sh", "/opt/start.sh"]
