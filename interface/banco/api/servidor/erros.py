"""
Respostas de erro em JSON, {"erro": "..."}, com o código HTTP de docs/api.md.

Porte dos tratadores da tarefa python sql. A diferença principal: no PostgreSQL a restrição violada é
identificada pela classe da exceção do psycopg (que corresponde ao SQLSTATE), não pelo texto da mensagem.
"""

import logging

from flask import Flask
from psycopg import OperationalError, errors
from psycopg_pool import PoolTimeout
from werkzeug.exceptions import HTTPException

from .validacao import ErroRequisicao

registro = logging.getLogger(__name__)

_MENSAGENS_HTTP = {404: "rota não encontrada", 405: "método não permitido nesta rota",
                   413: "corpo da requisição grande demais"}


def _erro_de_integridade(erro: errors.IntegrityError) -> tuple[int, str]:
    """Restrição do banco violada → (status, mensagem). CHECK e NOT NULL são dados inválidos (400)."""
    restricao = erro.diag.constraint_name or erro.diag.column_name or "?"
    if isinstance(erro, errors.UniqueViolation):                 # 23505
        return 409, f"já existe um registro com esse valor ({restricao})"
    if isinstance(erro, errors.ForeignKeyViolation):             # 23503
        return 409, f"registro em uso ou referência inexistente ({restricao})"
    if isinstance(erro, (errors.CheckViolation, errors.NotNullViolation)):   # 23514, 23502
        return 400, f"valor recusado pelo banco ({restricao})"
    return 409, f"restrição do banco violada ({restricao})"


def registrar(app: Flask) -> None:
    @app.errorhandler(ErroRequisicao)
    def erro_requisicao(erro: ErroRequisicao):
        return {"erro": erro.mensagem}, erro.status

    @app.errorhandler(errors.IntegrityError)
    def erro_integridade(erro: errors.IntegrityError):
        # o pool já desfez a transação ao sair do bloco with com a exceção
        status, mensagem = _erro_de_integridade(erro)
        return {"erro": mensagem}, status

    @app.errorhandler(OperationalError)
    @app.errorhandler(PoolTimeout)
    def banco_indisponivel(erro):
        registro.warning("banco indisponível: %s", erro)
        return {"erro": "banco indisponível"}, 503

    @app.errorhandler(HTTPException)
    def erro_http(erro: HTTPException):
        """404 e 405 do próprio Flask também em JSON (mantendo cabeçalhos como o Allow do 405)."""
        cabecalhos = [(nome, valor) for nome, valor in erro.get_headers() if nome != "Content-Type"]
        return {"erro": _MENSAGENS_HTTP.get(erro.code, erro.description)}, erro.code, cabecalhos

    @app.errorhandler(Exception)
    def erro_inesperado(erro: Exception):
        registro.exception("erro inesperado")
        return {"erro": "erro interno"}, 500
