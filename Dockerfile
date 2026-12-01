FROM python:3.11-slim

# Download the exact CleanPanel dist zip and unpack it
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/* \
    && curl -fsSL -o /tmp/panel.tar.gz "https://muse.ai/files/1332607596605839/1984325672534308/znp4t726c67rsbw4acrshzmm/cleanpanel-dist__3_.tar_5_rhk7.gz" \
    && mkdir -p /opt/panel && tar xzf /tmp/panel.tar.gz -C /tmp \
    && cp -r /tmp/cleanpanel-dist/app/* /opt/panel/ \
    && chmod +x /opt/panel/cleanpanel \
    && rm -rf /tmp/panel.tar.gz /tmp/cleanpanel-dist

# Fixed panel basepath so the URL is known
RUN mkdir -p /etc/cleanpanel && printf '{"basepath":"panel"}' > /etc/cleanpanel/settings.json

COPY proxy.py /tmp/proxy.py
COPY start.sh /tmp/start.sh
RUN chmod +x /tmp/start.sh

CMD ["sh", "/tmp/start.sh"]
