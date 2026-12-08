# Aplicação servidora: API REST em Flask, servida pelo gunicorn (padrão da aula 12.1).
#
# Na partida: `flask popular` faz o cadastro inicial (idempotente) e depois o gunicorn assume o processo (exec),
# recebendo os sinais do `docker stop`. Configuração por variáveis de ambiente (docker-compose.yml).
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY servidor/ servidor/
RUN useradd --create-home app
USER app

EXPOSE 5000
CMD ["sh", "-c", "flask --app 'servidor:criar_app()' popular && exec gunicorn --bind 0.0.0.0:5000 --workers 2 --access-logfile - 'servidor:criar_app()'"]
