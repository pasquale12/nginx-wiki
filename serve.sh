#!/bin/bash
set -euo pipefail

if [[ $EUID -eq 0 ]]; then
    echo "Do not run the documentation preview as root." >&2
    exit 1
fi

TMPFILE=$(mktemp /tmp/nginx-wiki.conf.XXXXXX)
trap 'rm -f -- "$TMPFILE"' EXIT

cat > "$TMPFILE" <<'NGINX'
error_log stderr info;
pid /dev/null;
daemon off;
master_process off;
events {}
http {
    access_log /dev/stderr;
    server_tokens off;
    types {
        text/html html;
        text/css css;
        application/javascript js;
        application/json json;
        application/xml xml;
        image/svg+xml svg;
        image/png png;
        image/jpeg jpg jpeg;
        image/gif gif;
        image/x-icon ico;
        font/woff woff;
        font/woff2 woff2;
        font/ttf ttf;
        application/vnd.ms-fontobject eot;
    }
    default_type application/octet-stream;
    server {
        listen 127.0.0.1:8080;
        server_name localhost;
        root .;
        autoindex off;
        add_header X-Content-Type-Options nosniff always;
        add_header X-Frame-Options DENY always;
        add_header Referrer-Policy no-referrer always;
        add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
        location / {
            limit_except GET { deny all; }
            try_files $uri $uri/ =404;
        }
    }
}
NGINX

nginx_bin=nginx
if [[ -n ${NGINX_PATH:-} ]]; then
    nginx_bin="${NGINX_PATH}/nginx"
fi
"$nginx_bin" -c "$TMPFILE" -p "$(pwd)/build/dirhtml/"
