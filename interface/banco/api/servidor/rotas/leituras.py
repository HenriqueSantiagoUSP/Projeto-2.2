"""
Leituras de sensores: a ingestão (POST /leituras), usada pelo controlador, e a consulta (lista com filtros e uma
leitura).

POST /leituras é idempotente pelo id_origem (UUID gerado no controlador): o reenvio de uma leitura já gravada
devolve 200 com a leitura existente, sem duplicar (docs/api.md, Ingestão).
"""

from flask import Blueprint, url_for

from ..banco import conexao
from ..daos import LeituraDAO, SensorDAO
from ..dominio import ESTADOS_POR_TIPO, TEMPERATURA_MAXIMA, TEMPERATURA_MINIMA, TIPOS_SENSOR
from ..validacao import (
    ErroRequisicao,
    buscar_ou_404,
    campo,
    campo_instante,
    campo_numero,
    campo_opcao,
    campo_uuid,
    instante_da_query,
    inteiro_da_query,
    ler_json,
    limite_da_query,
    opcao_da_query,
)

bp = Blueprint("leituras", __name__)


def validar_leitura(dados: dict) -> dict:
    """
    Confere o corpo de POST /leituras e devolve os campos convertidos. A temperatura traz `valor` (°C) e não traz
    `estado`; porta e presença trazem `estado` (da lista do tipo) e não trazem `valor`.
    """
    leitura = {
        "id_origem": campo_uuid(dados, "id_origem"),
        "site": campo(dados, "site", str),
        "quarto": campo(dados, "quarto", str),
        "tipo": campo_opcao(dados, "tipo", TIPOS_SENSOR),
        "lugar": campo(dados, "lugar", str),
        "ocorrido_em": campo_instante(dados, "ocorrido_em"),
    }
    if leitura["tipo"] == "temperatura":
        if dados.get("estado") is not None:
            raise ErroRequisicao(400, "leitura de temperatura não tem estado")
        valor = campo_numero(dados, "valor")
        if not TEMPERATURA_MINIMA <= valor <= TEMPERATURA_MAXIMA:
            raise ErroRequisicao(400, f"valor fora da faixa do sensor ({TEMPERATURA_MINIMA:g} a "
                                      f"{TEMPERATURA_MAXIMA:g} °C)")
        leitura.update(estado=None, valor=valor)
    else:
        if dados.get("valor") is not None:
            raise ErroRequisicao(400, f"leitura de {leitura['tipo']} não tem valor, só estado")
        leitura.update(estado=campo_opcao(dados, "estado", ESTADOS_POR_TIPO[leitura["tipo"]]), valor=None)
    return leitura


@bp.post("/leituras")
def receber_leitura():
    leitura = validar_leitura(ler_json())
    with conexao() as con:
        dao = LeituraDAO(con)
        existente = dao.buscar_por_origem(leitura["id_origem"])
        if existente:
            return existente, 200
        id_sensor = SensorDAO(con).id_por_chave(leitura["site"], leitura["quarto"], leitura["tipo"],
                                                 leitura["lugar"])
        if id_sensor is None:
            chave = "/".join(leitura[c] for c in ("site", "quarto", "tipo", "lugar"))
            raise ErroRequisicao(400, f"sensor não cadastrado: {chave}")
        id_leitura = dao.inserir(leitura["id_origem"], id_sensor, leitura["ocorrido_em"],
                                 leitura["estado"], leitura["valor"])
        if id_leitura is None:   # o mesmo id_origem foi gravado por outra requisição entre a busca e o INSERT
            return dao.buscar_por_origem(leitura["id_origem"]), 200
        gravada = dao.buscar(id_leitura)
    return gravada, 201, {"Location": url_for("leituras.buscar_leitura", id_leitura=id_leitura)}


@bp.get("/leituras")
def listar_leituras():
    """As mais novas primeiro. Filtros: id_quarto, id_sensor, tipo, desde (instante), limite (padrão 100)."""
    filtros = {"id_quarto": inteiro_da_query("id_quarto"), "id_sensor": inteiro_da_query("id_sensor"),
               "tipo": opcao_da_query("tipo", TIPOS_SENSOR), "desde": instante_da_query("desde"),
               "limite": limite_da_query(padrao=100)}
    with conexao() as con:
        return LeituraDAO(con).listar(**filtros)


@bp.get("/leituras/<int:id_leitura>")
def buscar_leitura(id_leitura: int):
    with conexao() as con:
        return buscar_ou_404(LeituraDAO(con).buscar(id_leitura), id_leitura, "leitura")
