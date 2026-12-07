# MQTT -> relational database bridge (ponte.py). Built with interface/ as the context (docker-compose.yml), to
# take the controller's hub package and SQLite schema from the banco submodule; interface/.dockerignore keeps
# everything else (.env included) out of the context.
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app
COPY banco/controlador/requirements.txt requisitos_controlador.txt
COPY ponte/requirements.txt requisitos_ponte.txt
RUN pip install --no-cache-dir -r requisitos_controlador.txt -r requisitos_ponte.txt

COPY banco/controlador/hub/ hub/
COPY banco/sql/controlador_sqlite.sql sql/controlador_sqlite.sql
COPY ponte/ponte.py .

# Unprivileged user; /data is created owned by it so the named volume inherits the owner.
RUN useradd --create-home app && mkdir /data && chown app /data
USER app

CMD ["python", "-u", "ponte.py"]
