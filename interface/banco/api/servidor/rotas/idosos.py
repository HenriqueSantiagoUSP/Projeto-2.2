"""
Idosos: CRUD, transferência de quarto e histórico (docs/api.md, Cadastro e Rotas extras).

O quarto de um idoso muda só pela transferência, que fecha a estadia atual no histórico e abre outra numa
transação. Por isso o PUT não troca o quarto. Admitir alguém num quarto (POST com id_quarto ou transferência)
confere a vaga com o quarto travado (SELECT … FOR UPDATE), para duas admissões simultâneas não lotarem o quarto.
"""

from flask import Blueprint, request, url_for

from ..banco import conexao
from ..daos import HistoricoDAO, IdosoDAO, QuartoDAO
from ..validacao import (
    ErroRequisicao,
    buscar_ou_404,
    campo,
    campo_data,
    hoje,
    ler_json,
    referencia,
)

bp = Blueprint("idosos", __name__)


def _conferir_vaga(con, id_quarto: int) -> None:
    """409 se o quarto (travado até o fim da transação) estiver cheio."""
    quarto = QuartoDAO(con).travar(id_quarto)
    ocupantes = QuartoDAO(con).ocupantes(id_quarto)
    if ocupantes >= quarto["capacidade"]:
        raise ErroRequisicao(409, f"{quarto['codigo']} está cheio ({ocupantes} de {quarto['capacidade']})")


@bp.get("/idosos")
def listar_idosos():
    """Todos, ou os que têm `nome` no nome (?nome=silva)."""
    nome = request.args.get("nome")
    with conexao() as con:
        dao = IdosoDAO(con)
        return dao.listar() if nome is None else dao.buscar_por_nome(nome)


@bp.get("/idosos/<int:id_idoso>")
def buscar_idoso(id_idoso: int):
    with conexao() as con:
        return buscar_ou_404(IdosoDAO(con).buscar(id_idoso), id_idoso, "idoso")


@bp.post("/idosos")
def criar_idoso():
    """Com id_quarto, confere a vaga e abre a estadia no histórico a partir de hoje."""
    dados = ler_json()
    with conexao() as con:
        novo = {"nome": campo(dados, "nome", str), "data_nascimento": campo_data(dados, "data_nascimento"),
                "id_quarto": referencia(QuartoDAO(con), dados, "id_quarto", obrigatorio=False)}
        if novo["id_quarto"] is not None:
            _conferir_vaga(con, novo["id_quarto"])
        idoso = IdosoDAO(con).inserir(novo)
        if novo["id_quarto"] is not None:
            HistoricoDAO(con).abrir(idoso["id_idoso"], novo["id_quarto"], hoje())
    return idoso, 201, {"Location": url_for(".buscar_idoso", id_idoso=idoso["id_idoso"])}


@bp.put("/idosos/<int:id_idoso>")
def atualizar_idoso(id_idoso: int):
    """Troca o nome e a data de nascimento. O quarto continua o mesmo (veja /transferencia)."""
    dados = ler_json()
    with conexao() as con:
        dao = IdosoDAO(con)
        atual = buscar_ou_404(dao.buscar(id_idoso), id_idoso, "idoso")
        if "id_quarto" in dados and campo(dados, "id_quarto", int, obrigatorio=False) != atual["id_quarto"]:
            raise ErroRequisicao(409, f"para mudar de quarto use POST /idosos/{id_idoso}/transferencia, "
                                      "que mantém o histórico")
        return dao.atualizar(id_idoso, {"nome": campo(dados, "nome", str),
                                        "data_nascimento": campo_data(dados, "data_nascimento")})


@bp.delete("/idosos/<int:id_idoso>")
def excluir_idoso(id_idoso: int):
    """O histórico vai junto (CASCADE); a pulseira e os alertas ficam, sem o idoso (SET NULL)."""
    with conexao() as con:
        if IdosoDAO(con).excluir(id_idoso) == 0:
            raise ErroRequisicao(404, f"idoso {id_idoso} não existe")
    return "", 204


@bp.post("/idosos/<int:id_idoso>/transferencia")
def transferir_idoso(id_idoso: int):
    """Muda o idoso de quarto (corpo: id_quarto e, opcional, data 'AAAA-MM-DD'; sem data, hoje)."""
    dados = ler_json()
    with conexao() as con:
        dao = IdosoDAO(con)
        idoso = buscar_ou_404(dao.travar(id_idoso), id_idoso, "idoso")
        id_quarto = referencia(QuartoDAO(con), dados, "id_quarto")
        dia = campo_data(dados, "data", obrigatorio=False) or hoje()
        if idoso["id_quarto"] == id_quarto:
            raise ErroRequisicao(409, f"o idoso já está no quarto {id_quarto}")
        aberta = HistoricoDAO(con).estadia_aberta(id_idoso)
        if aberta and dia < aberta["data_entrada"]:
            raise ErroRequisicao(400, f"a data da transferência é anterior à entrada no quarto atual "
                                      f"({aberta['data_entrada'].isoformat()})")
        _conferir_vaga(con, id_quarto)
        dao.transferir(id_idoso, id_quarto, dia)
        return dao.buscar(id_idoso)


@bp.get("/idosos/<int:id_idoso>/historico")
def historico_do_idoso(id_idoso: int):
    with conexao() as con:
        buscar_ou_404(IdosoDAO(con).buscar(id_idoso), id_idoso, "idoso")
        return HistoricoDAO(con).do_idoso(id_idoso)
