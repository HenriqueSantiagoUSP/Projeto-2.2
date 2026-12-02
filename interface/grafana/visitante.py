#!/usr/bin/env python3
"""
visitante.py — Garante, a cada `docker compose up`, o usuário de leitura do Grafana.

O provisionamento do Grafana só cobre fontes de dados e painéis, sem usuários. Então este script, rodado pelo
serviço `grafana-visitante` do docker-compose.yml, espera o Grafana responder e, pela API de admin:
- cria o usuário, se ele não existe;
- se já existe, volta a senha para a do .env (quem a trocou pela tela perde a troca);
- deixa o papel em Viewer: vê os painéis, não muda nada.

Depois termina. Rodar de novo só repete o mesmo resultado.

Variáveis de ambiente:
    GRAFANA_URL                                       padrão http://grafana:3000
    GRAFANA_ADMIN_USER, GRAFANA_ADMIN_PASSWORD        o admin do .env
    GRAFANA_VISITANTE_USER, GRAFANA_VISITANTE_PASSWORD o usuário de leitura (padrão visitante/visitante)
"""

import base64
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ESPERA_MAX_S = 180      # o Grafana leva de segundos a ~1 min para subir, conforme a máquina
INTERVALO_S = 2


class ErroVisitante(Exception):
    """O Grafana recusou uma etapa, ou a configuração não faz sentido."""


class ApiGrafana:
    """Chamadas à API HTTP do Grafana com o usuário admin (autenticação básica)."""

    def __init__(self, url, usuario, senha, timeout_s=10):
        self.url = url.rstrip("/")
        credencial = base64.b64encode(f"{usuario}:{senha}".encode()).decode()
        self.cabecalhos = {"Content-Type": "application/json", "Authorization": "Basic " + credencial}
        self.timeout_s = timeout_s

    def chamar(self, metodo, caminho, corpo=None):
        """Devolve (status HTTP, JSON da resposta ou {}). Falha de rede sobe como OSError."""
        dados = None if corpo is None else json.dumps(corpo).encode()
        pedido = urllib.request.Request(self.url + caminho, data=dados, method=metodo, headers=self.cabecalhos)
        try:
            with urllib.request.urlopen(pedido, timeout=self.timeout_s) as resposta:
                return resposta.status, _json(resposta.read())
        except urllib.error.HTTPError as erro:
            return erro.code, _json(erro.read())


def _json(bruto):
    try:
        return json.loads(bruto or b"{}")
    except ValueError:
        return {}


def esperar(api, limite_s=ESPERA_MAX_S, dormir=time.sleep, relogio=time.monotonic):
    """True quando o Grafana responde /api/health; False se não responder dentro do limite."""
    fim = relogio() + limite_s
    while True:
        try:
            status, _ = api.chamar("GET", "/api/health")
            if status == 200:
                return True
        except OSError:
            pass   # ainda subindo: conexão recusada ou fechada
        if relogio() >= fim:
            return False
        dormir(INTERVALO_S)


def garantir_visitante(api, login, senha, login_admin):
    """Cria ou atualiza o usuário de leitura. Devolve "criado" ou "atualizado"; ErroVisitante se algo falhar."""
    if not login or not senha:
        raise ErroVisitante("usuário ou senha do visitante vazios (GRAFANA_VISITANTE_* no .env)")
    if login == login_admin:
        raise ErroVisitante("o visitante não pode ser o admin: o papel dele cairia para Viewer")

    status, dados = api.chamar("GET", "/api/users/lookup?loginOrEmail=" + urllib.parse.quote(login))
    if status == 404:
        status, dados = api.chamar("POST", "/api/admin/users",
                                   {"name": "Visitante", "login": login, "password": senha, "OrgId": 1})
        if status != 200:
            raise ErroVisitante(f"criação recusada ({status}): {dados.get('message', '')}")
        id_usuario, feito = dados["id"], "criado"
    elif status == 200:
        id_usuario, feito = dados["id"], "atualizado"
        status, dados = api.chamar("PUT", f"/api/admin/users/{id_usuario}/password", {"password": senha})
        if status != 200:
            raise ErroVisitante(f"troca de senha recusada ({status}): {dados.get('message', '')}")
    else:
        raise ErroVisitante(f"consulta do usuário recusada ({status}): {dados.get('message', '')}")

    status, dados = api.chamar("PATCH", f"/api/org/users/{id_usuario}", {"role": "Viewer"})
    if status == 404:
        # O usuário existe, mas saiu da organização: entra de novo, já como Viewer.
        status, dados = api.chamar("POST", "/api/org/users", {"loginOrEmail": login, "role": "Viewer"})
    if status != 200:
        raise ErroVisitante(f"papel Viewer recusado ({status}): {dados.get('message', '')}")
    return feito


def main():
    login_admin = os.environ.get("GRAFANA_ADMIN_USER", "admin")
    api = ApiGrafana(os.environ.get("GRAFANA_URL", "http://grafana:3000"), login_admin,
                     os.environ.get("GRAFANA_ADMIN_PASSWORD", ""))
    login = os.environ.get("GRAFANA_VISITANTE_USER", "visitante")
    if not esperar(api):
        print(f"visitante: o Grafana não respondeu em {ESPERA_MAX_S} s", flush=True)
        return 1
    try:
        feito = garantir_visitante(api, login, os.environ.get("GRAFANA_VISITANTE_PASSWORD", ""), login_admin)
    except ErroVisitante as erro:
        print(f"visitante: {erro}", flush=True)
        return 1
    print(f"visitante: usuário \"{login}\" {feito}, com o papel Viewer (só leitura)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
