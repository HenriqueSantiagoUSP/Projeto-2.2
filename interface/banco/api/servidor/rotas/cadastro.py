"""
Cadastro (CRUD): ILPIs, quartos, sensores, cuidadores e pulseiras. Os idosos, que têm regras de quarto e
histórico, ficam em idosos.py. Contrato em docs/api.md (Cadastro); porte das rotas da tarefa python sql.

Formato comum: GET da lista (com filtros) e de um registro (404), POST (201 + Location), PUT (substitui os campos;
200), DELETE (204; 409 se o registro estiver em uso). Valor duplicado em coluna única vira 409 pelo tratador de
erros do banco (erros.py).
"""

from flask import Blueprint, request, url_for

from ..banco import conexao
from ..daos import CuidadorDAO, IdosoDAO, IlpiDAO, LeituraDAO, PulseiraDAO, QuartoDAO, SensorDAO
from ..dominio import TIPOS_SENSOR
from ..validacao import (
    ErroRequisicao,
    buscar_ou_404,
    campo,
    campo_codigo,
    campo_mac,
    campo_opcao,
    campo_positivo,
    inteiro_da_query,
    ler_json,
    limite_da_query,
    referencia,
)

bp = Blueprint("cadastro", __name__)


def _excluir(dao, identificador, recurso: str):
    if dao.excluir(identificador) == 0:
        raise ErroRequisicao(404, f"{recurso} {identificador} não existe")
    return "", 204


# ------------------------------------------------------------------------------------------------------- ILPIs

def _ilpi_do_json(con) -> dict:
    dados = ler_json()
    return {"nome": campo(dados, "nome", str), "site": campo_codigo(dados, "site"),
            "endereco": campo(dados, "endereco", str)}


@bp.get("/ilpis")
def listar_ilpis():
    with conexao() as con:
        return IlpiDAO(con).listar()


@bp.get("/ilpis/<int:id_ilpi>")
def buscar_ilpi(id_ilpi: int):
    with conexao() as con:
        return buscar_ou_404(IlpiDAO(con).buscar(id_ilpi), id_ilpi, "ILPI")


@bp.post("/ilpis")
def criar_ilpi():
    with conexao() as con:
        ilpi = IlpiDAO(con).inserir(_ilpi_do_json(con))
    return ilpi, 201, {"Location": url_for(".buscar_ilpi", id_ilpi=ilpi["id_ilpi"])}


@bp.put("/ilpis/<int:id_ilpi>")
def atualizar_ilpi(id_ilpi: int):
    with conexao() as con:
        dao = IlpiDAO(con)
        buscar_ou_404(dao.buscar(id_ilpi), id_ilpi, "ILPI")
        return dao.atualizar(id_ilpi, _ilpi_do_json(con))


@bp.delete("/ilpis/<int:id_ilpi>")
def excluir_ilpi(id_ilpi: int):
    with conexao() as con:
        return _excluir(IlpiDAO(con), id_ilpi, "ILPI")


@bp.get("/ilpis/<int:id_ilpi>/idosos")
def idosos_da_ilpi(id_ilpi: int):
    """JOIN: os idosos da ILPI, com o quarto e a pulseira."""
    with conexao() as con:
        buscar_ou_404(IlpiDAO(con).buscar(id_ilpi), id_ilpi, "ILPI")
        return IdosoDAO(con).da_ilpi(id_ilpi)


# ----------------------------------------------------------------------------------------------------- quartos

def _quarto_do_json(con) -> dict:
    dados = ler_json()
    return {"id_ilpi": referencia(IlpiDAO(con), dados, "id_ilpi"), "codigo": campo_codigo(dados, "codigo"),
            "capacidade": campo_positivo(dados, "capacidade", padrao=1)}


@bp.get("/quartos")
def listar_quartos():
    with conexao() as con:
        return QuartoDAO(con).listar(id_ilpi=inteiro_da_query("id_ilpi"))


@bp.get("/quartos/<int:id_quarto>")
def buscar_quarto(id_quarto: int):
    with conexao() as con:
        return buscar_ou_404(QuartoDAO(con).buscar(id_quarto), id_quarto, "quarto")


@bp.post("/quartos")
def criar_quarto():
    with conexao() as con:
        quarto = QuartoDAO(con).inserir(_quarto_do_json(con))
    return quarto, 201, {"Location": url_for(".buscar_quarto", id_quarto=quarto["id_quarto"])}


@bp.put("/quartos/<int:id_quarto>")
def atualizar_quarto(id_quarto: int):
    with conexao() as con:
        dao = QuartoDAO(con)
        buscar_ou_404(dao.travar(id_quarto), id_quarto, "quarto")
        dados = _quarto_do_json(con)
        ocupantes = dao.ocupantes(id_quarto)
        if dados["capacidade"] < ocupantes:
            raise ErroRequisicao(409, f"o quarto tem {ocupantes} ocupantes: a capacidade não pode ser menor")
        return dao.atualizar(id_quarto, dados)


@bp.delete("/quartos/<int:id_quarto>")
def excluir_quarto(id_quarto: int):
    with conexao() as con:
        return _excluir(QuartoDAO(con), id_quarto, "quarto")


@bp.get("/quartos/<int:id_quarto>/leituras")
def leituras_do_quarto(id_quarto: int):
    """JOIN: as últimas leituras dos sensores do quarto (?limite=50)."""
    limite = limite_da_query(padrao=50)
    with conexao() as con:
        buscar_ou_404(QuartoDAO(con).buscar(id_quarto), id_quarto, "quarto")
        return LeituraDAO(con).listar(id_quarto=id_quarto, limite=limite)


# ---------------------------------------------------------------------------------------------------- sensores

def _sensor_do_json(con) -> dict:
    dados = ler_json()
    return {"id_quarto": referencia(QuartoDAO(con), dados, "id_quarto"),
            "tipo": campo_opcao(dados, "tipo", TIPOS_SENSOR), "lugar": campo_codigo(dados, "lugar"),
            "modelo": campo(dados, "modelo", str)}


@bp.get("/sensores")
def listar_sensores():
    with conexao() as con:
        return SensorDAO(con).listar(id_quarto=inteiro_da_query("id_quarto"))


@bp.get("/sensores/<int:id_sensor>")
def buscar_sensor(id_sensor: int):
    with conexao() as con:
        return buscar_ou_404(SensorDAO(con).buscar(id_sensor), id_sensor, "sensor")


@bp.post("/sensores")
def criar_sensor():
    with conexao() as con:
        sensor = SensorDAO(con).inserir(_sensor_do_json(con))
    return sensor, 201, {"Location": url_for(".buscar_sensor", id_sensor=sensor["id_sensor"])}


@bp.put("/sensores/<int:id_sensor>")
def atualizar_sensor(id_sensor: int):
    with conexao() as con:
        dao = SensorDAO(con)
        buscar_ou_404(dao.buscar(id_sensor), id_sensor, "sensor")
        return dao.atualizar(id_sensor, _sensor_do_json(con))


@bp.delete("/sensores/<int:id_sensor>")
def excluir_sensor(id_sensor: int):
    """As leituras do sensor vão junto (ON DELETE CASCADE)."""
    with conexao() as con:
        return _excluir(SensorDAO(con), id_sensor, "sensor")


# -------------------------------------------------------------------------------------------------- cuidadores

def _cuidador_do_json(con) -> dict:
    dados = ler_json()
    return {"id_ilpi": referencia(IlpiDAO(con), dados, "id_ilpi"), "nome": campo(dados, "nome", str),
            "telegram_id": campo(dados, "telegram_id", str, obrigatorio=False)}


@bp.get("/cuidadores")
def listar_cuidadores():
    with conexao() as con:
        return CuidadorDAO(con).listar(id_ilpi=inteiro_da_query("id_ilpi"))


@bp.get("/cuidadores/<int:id_cuidador>")
def buscar_cuidador(id_cuidador: int):
    with conexao() as con:
        return buscar_ou_404(CuidadorDAO(con).buscar(id_cuidador), id_cuidador, "cuidador")


@bp.post("/cuidadores")
def criar_cuidador():
    with conexao() as con:
        cuidador = CuidadorDAO(con).inserir(_cuidador_do_json(con))
    return cuidador, 201, {"Location": url_for(".buscar_cuidador", id_cuidador=cuidador["id_cuidador"])}


@bp.put("/cuidadores/<int:id_cuidador>")
def atualizar_cuidador(id_cuidador: int):
    with conexao() as con:
        dao = CuidadorDAO(con)
        buscar_ou_404(dao.buscar(id_cuidador), id_cuidador, "cuidador")
        return dao.atualizar(id_cuidador, _cuidador_do_json(con))


@bp.delete("/cuidadores/<int:id_cuidador>")
def excluir_cuidador(id_cuidador: int):
    """Os alertas que ele atendeu ficam, sem o cuidador (ON DELETE SET NULL)."""
    with conexao() as con:
        return _excluir(CuidadorDAO(con), id_cuidador, "cuidador")


# --------------------------------------------------------------------------------------------------- pulseiras
# O id da pulseira é o MAC (texto), então a URL é /pulseiras/<id_pulseira>, sem <int:>.

@bp.get("/pulseiras")
def listar_pulseiras():
    """Todas, ou só as reservas (sem dono) com ?reserva=true."""
    reserva = request.args.get("reserva")
    if reserva not in (None, "true"):
        raise ErroRequisicao(400, "use ?reserva=true para listar só as pulseiras reserva")
    with conexao() as con:
        dao = PulseiraDAO(con)
        return dao.reservas() if reserva else dao.listar()


@bp.get("/pulseiras/<id_pulseira>")
def buscar_pulseira(id_pulseira: str):
    with conexao() as con:
        return buscar_ou_404(PulseiraDAO(con).buscar(id_pulseira), id_pulseira, "pulseira")


@bp.post("/pulseiras")
def criar_pulseira():
    dados = ler_json()
    with conexao() as con:
        pulseira = PulseiraDAO(con).inserir({
            "id_pulseira": campo_mac(dados, "id_pulseira"),
            "id_idoso": referencia(IdosoDAO(con), dados, "id_idoso", obrigatorio=False),
        })
    return pulseira, 201, {"Location": url_for(".buscar_pulseira", id_pulseira=pulseira["id_pulseira"])}


@bp.put("/pulseiras/<id_pulseira>")
def atualizar_pulseira(id_pulseira: str):
    """Entrega a pulseira a um idoso (id_idoso) ou a devolve para a reserva (id_idoso null)."""
    dados = ler_json()
    with conexao() as con:
        dao = PulseiraDAO(con)
        buscar_ou_404(dao.buscar(id_pulseira), id_pulseira, "pulseira")
        return dao.atualizar(id_pulseira, {"id_idoso": referencia(IdosoDAO(con), dados, "id_idoso",
                                                                  obrigatorio=False)})


@bp.delete("/pulseiras/<id_pulseira>")
def excluir_pulseira(id_pulseira: str):
    """Os alertas da pulseira ficam, sem ela (ON DELETE SET NULL)."""
    with conexao() as con:
        return _excluir(PulseiraDAO(con), id_pulseira, "pulseira")
