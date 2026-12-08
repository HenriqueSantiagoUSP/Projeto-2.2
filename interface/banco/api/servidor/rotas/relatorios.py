"""Relatórios: consultas JOIN + GROUP BY que não pertencem a um único recurso (docs/api.md, Relatórios)."""

from flask import Blueprint

from ..banco import conexao
from ..daos import AlertaDAO, LeituraDAO

bp = Blueprint("relatorios", __name__, url_prefix="/relatorios")


@bp.get("/alertas-ativos")
def alertas_ativos():
    """Alertas abertos, com a ILPI, o quarto, o idoso e há quantos minutos estão abertos."""
    with conexao() as con:
        return AlertaDAO(con).ativos()


@bp.get("/atendimentos")
def atendimentos():
    """Alertas resolvidos por cuidador e o tempo médio até a resolução, em minutos."""
    with conexao() as con:
        return AlertaDAO(con).atendimentos_por_cuidador()


@bp.get("/temperatura")
def temperatura():
    """Média, mínima, máxima e última temperatura de cada quarto."""
    with conexao() as con:
        return LeituraDAO(con).temperatura_por_quarto()
