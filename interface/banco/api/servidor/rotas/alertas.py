"""
Alertas do hub: a ingestão (POST /alertas), usada pelo controlador; a consulta (lista e um alerta); a resolução por
um cuidador; quem estava no quarto; a exclusão.

POST /alertas cria ou atualiza o alerta identificado por (site, quarto, id_origem): é assim que o hub informa um
alerta novo e, depois, o encerramento dele. Regras em docs/api.md (Ingestão, POST /alertas).
"""

from datetime import UTC, datetime

from flask import Blueprint, url_for

from ..banco import conexao
from ..daos import AlertaDAO, CuidadorDAO, PulseiraDAO, QuartoDAO
from ..dominio import ESTADOS_ALERTA, TIPOS_ALERTA
from ..validacao import (
    ErroRequisicao,
    buscar_ou_404,
    campo,
    campo_instante,
    campo_mac,
    campo_opcao,
    inteiro_da_query,
    ler_json,
    limite_da_query,
    opcao_da_query,
    referencia,
)

bp = Blueprint("alertas", __name__)


def validar_alerta(dados: dict) -> dict:
    """Confere o corpo de POST /alertas e devolve os campos convertidos."""
    alerta = {
        "id_origem": campo(dados, "id_origem", str),
        "site": campo(dados, "site", str),
        "quarto": campo(dados, "quarto", str),
        "tipo": campo_opcao(dados, "tipo", TIPOS_ALERTA),
        "estado": campo_opcao(dados, "estado", ESTADOS_ALERTA, obrigatorio=False) or "ativo",
        "inicio": campo_instante(dados, "inicio"),
        "fim": campo_instante(dados, "fim", obrigatorio=False),
        "id_pulseira": campo_mac(dados, "id_pulseira", obrigatorio=False),
        "detalhe": campo(dados, "detalhe", str, obrigatorio=False),
    }
    if alerta["estado"] == "ativo" and alerta["fim"] is not None:
        raise ErroRequisicao(400, "alerta ativo não tem fim")
    if alerta["estado"] != "ativo" and alerta["fim"] is None:
        raise ErroRequisicao(400, f"alerta {alerta['estado']} precisa do campo fim")
    if alerta["fim"] is not None and alerta["fim"] < alerta["inicio"]:
        raise ErroRequisicao(400, "fim antes do início")
    return alerta


@bp.post("/alertas")
def receber_alerta():
    alerta = validar_alerta(ler_json())
    with conexao() as con:
        id_quarto = QuartoDAO(con).id_por_chave(alerta["site"], alerta["quarto"])
        if id_quarto is None:
            raise ErroRequisicao(400, f"quarto não cadastrado: {alerta['site']}/{alerta['quarto']}")
        if alerta["id_pulseira"] is not None and not PulseiraDAO(con).existe(alerta["id_pulseira"]):
            raise ErroRequisicao(400, f"pulseira não cadastrada: {alerta['id_pulseira']}")
        dao = AlertaDAO(con)

        atual = dao.travar_por_origem(id_quarto, alerta["id_origem"])
        if atual is None:
            id_idoso = dao.idoso_do_alerta(id_quarto, alerta["id_pulseira"])
            novo = dao.inserir(alerta, id_quarto, id_idoso)
            if novo is not None:
                return dao.buscar(novo), 201, {"Location": url_for("alertas.buscar_alerta", id_alerta=novo)}
            atual = dao.travar_por_origem(id_quarto, alerta["id_origem"])   # gravado por outra requisição agora

        if (atual["tipo"], atual["inicio"]) != (alerta["tipo"], alerta["inicio"]):
            raise ErroRequisicao(409, f"o alerta {alerta['id_origem']} já existe com outro tipo ou início")
        if atual["estado"] == alerta["estado"]:
            return dao.buscar(atual["id_alerta"]), 200      # reenvio: nada muda
        if atual["estado"] != "ativo":
            raise ErroRequisicao(409, "alerta já encerrado")
        dao.encerrar(atual["id_alerta"], alerta["estado"], alerta["fim"], alerta["detalhe"])
        return dao.buscar(atual["id_alerta"]), 200


@bp.get("/alertas/<int:id_alerta>")
def buscar_alerta(id_alerta: int):
    with conexao() as con:
        return buscar_ou_404(AlertaDAO(con).buscar(id_alerta), id_alerta, "alerta")


@bp.get("/alertas")
def listar_alertas():
    """Os mais novos primeiro. Filtros: estado, id_quarto, tipo, limite (padrão 100)."""
    filtros = {"estado": opcao_da_query("estado", ESTADOS_ALERTA), "id_quarto": inteiro_da_query("id_quarto"),
               "tipo": opcao_da_query("tipo", TIPOS_ALERTA), "limite": limite_da_query(padrao=100)}
    with conexao() as con:
        return AlertaDAO(con).listar(**filtros)


@bp.delete("/alertas/<int:id_alerta>")
def excluir_alerta(id_alerta: int):
    with conexao() as con:
        if AlertaDAO(con).excluir(id_alerta) == 0:
            raise ErroRequisicao(404, f"alerta {id_alerta} não existe")
    return "", 204


@bp.post("/alertas/<int:id_alerta>/resolucao")
def resolver_alerta(id_alerta: int):
    """Um cuidador da mesma ILPI encerra o alerta (corpo: id_cuidador e, opcional, fim; sem fim, agora)."""
    dados = ler_json()
    with conexao() as con:
        dao = AlertaDAO(con)
        alerta = buscar_ou_404(dao.travar(id_alerta), id_alerta, "alerta")
        id_cuidador = referencia(CuidadorDAO(con), dados, "id_cuidador")
        fim = campo_instante(dados, "fim", obrigatorio=False) or datetime.now(UTC).replace(microsecond=0)
        if alerta["estado"] != "ativo":
            raise ErroRequisicao(409, f"o alerta já está {alerta['estado']}")
        if CuidadorDAO(con).buscar(id_cuidador)["id_ilpi"] != alerta["id_ilpi"]:
            raise ErroRequisicao(409, "o cuidador é de outra ILPI")
        if fim < alerta["inicio"]:
            raise ErroRequisicao(400, "fim antes do início do alerta")
        dao.encerrar(id_alerta, "resolvido", fim, None, id_cuidador)
        return dao.buscar(id_alerta)


@bp.get("/alertas/<int:id_alerta>/ocupantes")
def ocupantes_do_alerta(id_alerta: int):
    """JOIN com o histórico: quem estava no quarto no dia do início do alerta."""
    with conexao() as con:
        buscar_ou_404(AlertaDAO(con).buscar(id_alerta), id_alerta, "alerta")
        return AlertaDAO(con).ocupantes(id_alerta)
