"""
Chave de API obrigatória, com papéis (docs/api.md, Autenticação), no padrão da aula 11.1 (slides 28–33).

Toda requisição precisa do cabeçalho X-API-Key, exceto as rotas de ROTAS_PUBLICAS. A conferência é global, num
before_request, e compara em tempo constante (hmac.compare_digest), para o tempo de resposta não revelar quantos
caracteres da chave estão certos. Cada chave configurada tem um papel, e cada papel pode um conjunto de operações
(a matriz de permissões do slide 33):

| Papel        | Variável              | Pode                                              |
|--------------|-----------------------|---------------------------------------------------|
| administração| API_KEY (obrigatória) | tudo                                              |
| controlador  | API_KEY_CONTROLADOR   | só enviar: POST /leituras e POST /alertas         |
| consulta     | API_KEY_CONSULTA      | só ler: GET em qualquer rota                      |

Chave ausente ou desconhecida → 401. Chave conhecida, mas sem permissão para a operação → 403. As chaves de
controlador e de consulta são opcionais: sem elas, só a de administração existe (e pode tudo).
"""

import hmac
import logging

from flask import Flask, g, request

registro = logging.getLogger(__name__)

CABECALHO = "X-API-Key"
ROTAS_PUBLICAS = {"saude.saude"}   # endpoints (blueprint.função): só o healthcheck
TAMANHO_MINIMO_RECOMENDADO = 16

ADMINISTRACAO, CONTROLADOR, CONSULTA = "administracao", "controlador", "consulta"
VARIAVEIS = {ADMINISTRACAO: "API_KEY", CONTROLADOR: "API_KEY_CONTROLADOR", CONSULTA: "API_KEY_CONSULTA"}

# o que o controlador pode: as duas rotas de ingestão
_ENVIO = {("POST", "leituras.receber_leitura"), ("POST", "alertas.receber_alerta")}


def permitido(papel: str, metodo: str, endpoint: str | None) -> bool:
    """A matriz de permissões: o papel pode fazer `metodo` em `endpoint`?"""
    if papel == ADMINISTRACAO:
        return True
    if papel == CONTROLADOR:
        return (metodo, endpoint) in _ENVIO
    if papel == CONSULTA:
        return metodo in ("GET", "HEAD")
    return False


def registrar(app: Flask, chaves: dict[str, str]) -> None:
    """
    `chaves`: papel → chave (as vazias são ignoradas). A de administração é obrigatória: sem ela a API não sobe,
    o que é melhor do que aceitar qualquer requisição. Chaves repetidas entre papéis também impedem a partida.
    """
    configuradas = {papel: chave for papel, chave in chaves.items() if chave}
    if ADMINISTRACAO not in configuradas:
        raise RuntimeError("a variável de ambiente API_KEY não está definida")
    if len(set(configuradas.values())) < len(configuradas):
        raise RuntimeError("as chaves de API dos papéis têm de ser diferentes entre si")
    for papel, chave in configuradas.items():
        if len(chave) < TAMANHO_MINIMO_RECOMENDADO:
            registro.warning("a chave do papel %s (%s) tem menos de %d caracteres: use uma chave longa e aleatória",
                             papel, VARIAVEIS[papel], TAMANHO_MINIMO_RECOMENDADO)
    esperadas = [(papel, chave.encode("utf-8")) for papel, chave in configuradas.items()]

    @app.before_request
    def verificar_chave():
        if request.endpoint in ROTAS_PUBLICAS:
            return None
        recebida = request.headers.get(CABECALHO, "").encode("utf-8")
        papel = None
        for nome, esperada in esperadas:              # compara com todas, sem parar na primeira
            if hmac.compare_digest(recebida, esperada):
                papel = nome
        if papel is None:
            return {"erro": "chave de API ausente ou inválida"}, 401
        if not permitido(papel, request.method, request.endpoint):
            return {"erro": f"a chave de {papel} não permite esta operação"}, 403
        g.papel = papel
        return None
