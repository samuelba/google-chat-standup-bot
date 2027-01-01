FROM python:3.14-alpine

COPY requirements.txt /tmp/requirements.txt
RUN apk add --no-cache bash libpq tzdata && \
    apk add --no-cache --virtual .build-deps gcc musl-dev libpq-dev && \
    pip install --no-cache-dir -r /tmp/requirements.txt && \
    apk del .build-deps

ENV CRON_CMD="/usr/local/bin/python3 /root/bot/trigger_standup_dialog.py"
ENV TIMESTAMP=false
ENV CRONFILE=/etc/crontabs/root
ENV LOGS_DIR=/root/logs
ENV PYTHONPATH=/root

COPY bot /root/bot
COPY entrypoint.sh /root
COPY credentials /root/credentials

EXPOSE 5000
STOPSIGNAL SIGINT

WORKDIR /root
ENTRYPOINT ["/bin/bash", "/root/entrypoint.sh"]
