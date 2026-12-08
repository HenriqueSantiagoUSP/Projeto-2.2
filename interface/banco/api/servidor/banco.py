"""
Conexão com o PostgreSQL: um pool de conexões do psycopg 3 por processo.

Cada worker do gunicorn chama criar_app() e ganha o seu pool. As rotas pegam uma conexão com conexao():

    with conexao() as con:
        LeituraDAO(con).buscar(1)

Ao sair do bloco a conexão volta para o pool, com COMMIT se deu tudo certo e ROLLBACK se houve exceção. As linhas
vêm como dicionários (dict_row).
"""

import os

from flask import current_app
from psycopg.conninfo import make_conninfo
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

ESPERA_CONEXAO = 5   # s: tempo máximo esperando uma conexão livre (ou o banco voltar) antes de responder 503


def conninfo_do_ambiente() -> str:
    """
    Monta a conexão a partir das variáveis POSTGRES_* (as mesmas do contêiner db, no .env).

    Usa parâmetros separados em vez de uma URL para que a senha possa ter qualquer caractere.
    """
    faltando = [nome for nome in ("POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD") if not os.environ.get(nome)]
    if faltando:
        raise RuntimeError(f"variáveis de ambiente não definidas: {', '.join(faltando)}")
    return make_conninfo(
        host=os.environ.get("POSTGRES_HOST", "db"),
        port=os.environ.get("POSTGRES_PORT", "5432"),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=5,
        application_name="api",
    )


def criar_pool(conninfo: str) -> ConnectionPool:
    """
    Pool aberto já na criação: se o banco ainda não estiver no ar, o pool tenta de novo sozinho, e as rotas
    respondem 503 até ele voltar. check_connection descarta conexões mortas (por exemplo, depois de o banco
    reiniciar) antes de entregá-las.
    """
    return ConnectionPool(
        conninfo,
        min_size=1,
        max_size=5,
        timeout=ESPERA_CONEXAO,
        kwargs={"row_factory": dict_row},
        check=ConnectionPool.check_connection,
        name="api",
        open=True,
    )


def conexao(timeout: float | None = None):
    """Conexão do pool da aplicação atual, para usar num bloco with."""
    return current_app.extensions["pool"].connection(timeout=timeout)
