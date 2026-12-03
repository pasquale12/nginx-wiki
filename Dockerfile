FROM python:3.12-slim AS build
ENV PIP_DISABLE_PIP_VERSION_CHECK=1 PYTHONDONTWRITEBYTECODE=1
RUN groupadd --gid 10001 builder && useradd --uid 10001 --gid 10001 --create-home builder \
    && mkdir -p /work && chown 10001:10001 /work
WORKDIR /work
USER 10001:10001
COPY --chown=10001:10001 requirements.txt ./
RUN python -m venv /work/.venv \
    && /work/.venv/bin/python -m pip install --no-cache-dir --upgrade pip==26.2.0 \
    && /work/.venv/bin/python -m pip install --no-cache-dir -r requirements.txt \
    && /work/.venv/bin/python -m pip check
COPY --chown=10001:10001 source/ ./source/
RUN --network=none /work/.venv/bin/sphinx-build -W -a -b dirhtml source /work/site

FROM nginx/nginx-unprivileged:stable-alpine
COPY docker/nginx.conf /etc/nginx/nginx.conf
COPY --from=build /work/site/ /usr/share/nginx/html/wiki/
USER 101:101
EXPOSE 8080
ENTRYPOINT ["nginx", "-g", "daemon off;"]
