#!/bin/sh
# Second init script of the central's PostgreSQL (after 01_api_postgres.sql, the schema from the banco submodule).
# Creates the read-only role the Grafana uses for the "Alertas e atendimentos" dashboard: it can SELECT, nothing
# else. Writes go only through the API. Like every /docker-entrypoint-initdb.d script, it runs only once, when the
# data volume is empty: to change GRAFANA_PG_PASSWORD later, use ALTER ROLE (interface/README.md).
set -eu

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
     -v senha="$GRAFANA_PG_PASSWORD" -v banco="$POSTGRES_DB" <<'SQL'
CREATE ROLE grafana_leitura LOGIN PASSWORD :'senha';
GRANT CONNECT ON DATABASE :"banco" TO grafana_leitura;
GRANT USAGE ON SCHEMA public TO grafana_leitura;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO grafana_leitura;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO grafana_leitura;
SQL
