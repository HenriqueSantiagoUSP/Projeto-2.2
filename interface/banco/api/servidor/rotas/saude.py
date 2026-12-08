"""GET /saude: a API está no ar e fala com o banco. Única rota sem chave (healthcheck do Compose)."""

from flask import Blueprint
from psycopg import OperationalError
from psycopg_pool import PoolTimeout

from ..banco import conexao

bp = Blueprint("saude", __name__)


@bp.get("/saude")
def saude():
    try:
        with conexao(timeout=2) as con:
            con.execute("SELECT 1")
    except (OperationalError, PoolTimeout):
        return {"erro": "banco indisponível"}, 503
    return {"situacao": "ok"}
