#!/usr/bin/env python3
"""
cadastro.py — Garante, a cada `docker compose up`, a pulseira real do protótipo no banco relacional.

O cadastro inicial da API (banco/api/servidor/cadastro_inicial.py, rodado pelo próprio contêiner da API) cria as
ILPIs, os quartos, os sensores, os residentes e as pulseiras fictícias, entre elas a a1b2c3, a do simulador.py. A
pulseira de verdade tem outro MAC, e a API recusa alerta de pulseira não cadastrada. Este script, rodado pelo
serviço `banco-cadastro` do docker-compose.yml, usa a chave de administração para:
- cadastrar a pulseira real (PULSEIRA_REAL), se ela ainda não existe;
- se ela não tem dono, entregá-la a um residente do quarto do hub: o que usa a pulseira fictícia
  PULSEIRA_SUBSTITUIDA (essa volta à reserva) ou, na falta dele, um residente sem pulseira.

Com isso, o alerta de uma queda real chega ao banco com o residente certo. Depois termina; rodar de novo não muda
nada. Sem PULSEIRA_REAL, não faz nada.

Variáveis de ambiente:
    API_URL                 padrão http://api:5000
    API_KEY                 a chave de administração da API
    PULSEIRA_REAL           MAC da pulseira (3 últimos bytes, 6 hexadecimais minúsculos), ex.: 471180
    SITE, QUARTO            a ILPI e o quarto do hub (padrão butanta / quarto101)
    PULSEIRA_SUBSTITUIDA    a pulseira fictícia que cede o residente (padrão b2c3d4)
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ESPERA_MAX_S = 120
INTERVALO_S = 2
MAC = re.compile(r"^[0-9a-f]{6}$")


class ErroCadastro(Exception):
    """A API recusou uma etapa, ou a configuração não faz sentido."""


class ApiBanco:
    """Chamadas à API REST do banco com a chave de administração (cabeçalho X-API-Key)."""

    def __init__(self, url, chave, timeout_s=10):
        self.url = url.rstrip("/")
        self.cabecalhos = {"Content-Type": "application/json", "X-API-Key": chave}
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
    """True quando a API responde /saude; False se não responder dentro do limite."""
    fim = relogio() + limite_s
    while True:
        try:
            status, _ = api.chamar("GET", "/saude")
            if status == 200:
                return True
        except OSError:
            pass
        if relogio() >= fim:
            return False
        dormir(INTERVALO_S)


def _erro(etapa, status, dados):
    return ErroCadastro(f"{etapa} recusada ({status}): {dados.get('erro', '') if isinstance(dados, dict) else ''}")


def garantir_pulseira(api, real, site, quarto, substituida):
    """Cadastra a pulseira real e a entrega a um residente do quarto. Devolve o que foi feito, em texto."""
    if not MAC.match(real or ""):
        raise ErroCadastro(f"PULSEIRA_REAL inválida: {real!r} (6 hexadecimais minúsculos, ex.: 471180)")

    status, pulseira = api.chamar("GET", f"/pulseiras/{real}")
    if status == 200 and pulseira.get("id_idoso") is not None:
        return f"pulseira {real} já vinculada ao residente {pulseira['id_idoso']}"
    if status == 404:
        status, dados = api.chamar("POST", "/pulseiras", {"id_pulseira": real})
        if status not in (201, 409):            # 409: cadastrada agora por outra execução
            raise _erro("criação da pulseira", status, dados)
    elif status != 200:
        raise _erro("consulta da pulseira", status, pulseira)

    status, ilpis = api.chamar("GET", "/ilpis")
    if status != 200:
        raise _erro("lista de ILPIs", status, ilpis)
    id_ilpi = next((i["id_ilpi"] for i in ilpis if i.get("site") == site), None)
    if id_ilpi is None:
        raise ErroCadastro(f"ILPI {site} não cadastrada")
    status, residentes = api.chamar("GET", f"/ilpis/{id_ilpi}/idosos")
    if status != 200:
        raise _erro("lista de residentes", status, residentes)
    do_quarto = [r for r in residentes if r.get("quarto") == quarto]
    escolhido = (next((r for r in do_quarto if r.get("id_pulseira") == substituida), None)
                 or next((r for r in do_quarto if r.get("id_pulseira") is None), None))
    if escolhido is None:
        raise ErroCadastro(f"nenhum residente de {site}/{quarto} com a pulseira {substituida} ou sem pulseira")

    if escolhido.get("id_pulseira") is not None:
        status, dados = api.chamar("PUT", f"/pulseiras/{escolhido['id_pulseira']}", {"id_idoso": None})
        if status != 200:
            raise _erro("devolução da pulseira fictícia à reserva", status, dados)
    status, dados = api.chamar("PUT", f"/pulseiras/{real}", {"id_idoso": escolhido["id_idoso"]})
    if status != 200:
        raise _erro("vínculo da pulseira real", status, dados)
    return f"pulseira {real} vinculada a {escolhido['nome']} ({site}/{quarto})"


def main():
    real = os.environ.get("PULSEIRA_REAL", "").strip().lower()
    if not real:
        print("banco-cadastro: sem PULSEIRA_REAL no .env, nada a fazer", flush=True)
        return 0
    api = ApiBanco(os.environ.get("API_URL", "http://api:5000"), os.environ.get("API_KEY", ""))
    if not esperar(api):
        print(f"banco-cadastro: a API não respondeu em {ESPERA_MAX_S} s", flush=True)
        return 1
    try:
        feito = garantir_pulseira(api, real, os.environ.get("SITE") or "butanta",
                                  os.environ.get("QUARTO") or "quarto101",
                                  os.environ.get("PULSEIRA_SUBSTITUIDA") or "b2c3d4")
    except (ErroCadastro, OSError) as erro:
        print(f"banco-cadastro: {erro}", flush=True)
        return 1
    print(f"banco-cadastro: {feito}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
