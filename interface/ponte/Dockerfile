# MQTT -> relational database bridge (ponte.py). Built with interface/ as the context (docker-compose.yml), to
# take the send queue (banco/hub) and its SQLite schema from interface/banco; interface/.dockerignore keeps
# everything else (.env included) out of the context.
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app
COPY ponte/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY banco/hub/ hub/
COPY banco/sql/controlador_sqlite.sql sql/controlador_sqlite.sql
COPY ponte/ponte.py .

# Unprivileged user; /data is created owned by it so the named volume inherits the owner.
RUN useradd --create-home app && mkdir /data && chown app /data
USER app

CMD ["python", "-u", "ponte.py"]
