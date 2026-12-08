"""
Envio das leituras e dos alertas pendentes à API com o HTTPie (exigência do enunciado), executado como subprocesso.

Para cada item, o comando é montado como lista de argumentos (sem shell, então nenhum valor é interpretado):

    http --ignore-stdin --check-status --timeout=5 --print=hb POST <API_URL>/leituras X-API-Key:<chave>
         id_origem=… site=… quarto=… tipo=… lugar=… ocorrido_em=… valor:=23.5   (ou estado=aberta)

`campo=texto` vira string JSON e `campo:=23.5` vira número JSON. Com --check-status, o código de saída do HTTPie
diz o que aconteceu (0 = 2xx, 4 = 4xx, 5 = 5xx, 2 = tempo esgotado, 1 = erro de rede), e --print=hb põe a linha
de status e o corpo da resposta na saída, de onde saem o código HTTP e a mensagem de erro.

O que fazer com cada resultado (docs/arquitetura.md, Fluxo do controlador):
- 2xx: enviada;
- 401/403: chave errada, um erro de configuração e não do dado: a leitura continua pendente e a rodada para;
- outros 4xx: rejeitada (o dado nunca será aceito, não adianta reenviar);
- 5xx, tempo esgotado, rede: continua pendente, e a rodada para (a API deve estar fora do ar).

Depois de uma falha, o envio inteiro espera (Espera): 10, 20, 40… até 300 s entre tentativas. A falha é da API, não
da linha, então a espera vale para tudo e a ordem dos envios se mantém. Os alertas vão antes das leituras.
"""

import json
import logging
import re
import subprocess
import time
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

from . import banco_local

registro = logging.getLogger(__name__)

TEMPO_LIMITE_HTTP = 5        # s, passado ao HTTPie
TEMPO_LIMITE_PROCESSO = 20   # s, para o subprocesso inteiro

_LINHA_STATUS = re.compile(r"^HTTP/[\d.]+ (\d{3})", re.MULTILINE)


@dataclass(frozen=True)
class Resultado:
    situacao: str                # 'enviada', 'rejeitada', 'configuracao' ou 'falha'
    status_http: int | None
    erro: str | None = None

    @property
    def tentar_de_novo(self) -> bool:
        return self.situacao in ("configuracao", "falha")


def comando_leitura(api_url: str, api_key: str, leitura) -> list[str]:
    """Argumentos do HTTPie para enviar uma leitura (linha de banco_local.pendentes ou dicionário)."""
    comando = [
        "http", "--ignore-stdin", "--check-status", f"--timeout={TEMPO_LIMITE_HTTP}", "--print=hb",
        "POST", f"{api_url.rstrip('/')}/leituras",
        f"X-API-Key:{api_key}",
        f"id_origem={leitura['id_origem']}",
        f"site={leitura['site']}",
        f"quarto={leitura['quarto']}",
        f"tipo={leitura['tipo']}",
        f"lugar={leitura['lugar']}",
        f"ocorrido_em={leitura['ocorrido_em']}",
    ]
    if leitura["valor"] is not None:
        comando.append(f"valor:={leitura['valor']}")     # := número JSON
    else:
        comando.append(f"estado={leitura['estado']}")
    return comando


def comando_alerta(api_url: str, api_key: str, alerta) -> list[str]:
    """Argumentos do HTTPie para enviar um alerta (linha de banco_local.alertas_pendentes ou dicionário)."""
    comando = [
        "http", "--ignore-stdin", "--check-status", f"--timeout={TEMPO_LIMITE_HTTP}", "--print=hb",
        "POST", f"{api_url.rstrip('/')}/alertas",
        f"X-API-Key:{api_key}",
        f"id_origem={alerta['id_origem']}",
        f"site={alerta['site']}",
        f"quarto={alerta['quarto']}",
        f"tipo={alerta['tipo']}",
        f"estado={alerta['estado']}",
        f"inicio={alerta['inicio']}",
    ]
    for campo in ("fim", "id_pulseira", "detalhe"):
        if alerta[campo] is not None:
            comando.append(f"{campo}={alerta[campo]}")
    return comando


class Espera:
    """
    Espera exponencial do envio depois de falhas da API: 10, 20, 40… até `maximo` segundos. Um envio que funciona
    zera a contagem. `relogio` existe para os testes.
    """

    def __init__(self, base: float = 10, maximo: float = 300, relogio=time.monotonic):
        self.base, self.maximo, self.relogio = base, maximo, relogio
        self.falhas = 0
        self.liberado_em: float | None = None

    def pode_enviar(self) -> bool:
        return self.liberado_em is None or self.relogio() >= self.liberado_em

    def segundos_restantes(self) -> float:
        return 0.0 if self.pode_enviar() else self.liberado_em - self.relogio()

    def falhou(self) -> float:
        """Registra uma falha e devolve quantos segundos esperar até a próxima tentativa."""
        self.falhas += 1
        segundos = min(self.base * 2 ** (self.falhas - 1), self.maximo)
        self.liberado_em = self.relogio() + segundos
        return segundos

    def funcionou(self) -> None:
        self.falhas = 0
        self.liberado_em = None


def _mensagem_da_resposta(saida: str) -> str | None:
    """O campo "erro" do corpo JSON (depois da linha em branco que separa cabeçalhos e corpo), ou o corpo cru."""
    _, _, corpo = saida.replace("\r\n", "\n").partition("\n\n")
    corpo = corpo.strip()
    if not corpo:
        return None
    try:
        return json.loads(corpo).get("erro") or corpo[:200]
    except (ValueError, AttributeError):
        return corpo[:200]


def interpretar(codigo_saida: int, saida: str, erros: str) -> Resultado:
    """Resultado de uma execução do HTTPie, pelo código de saída e pela linha de status da resposta."""
    achado = _LINHA_STATUS.search(saida)
    status = int(achado.group(1)) if achado else None
    if codigo_saida == 0 and status is not None and 200 <= status < 300:
        return Resultado("enviada", status)
    if status in (401, 403):
        return Resultado("configuracao", status, _mensagem_da_resposta(saida))
    if status is not None and 400 <= status < 500:
        return Resultado("rejeitada", status, _mensagem_da_resposta(saida))
    if status is not None:
        return Resultado("falha", status, _mensagem_da_resposta(saida) or f"HTTP {status}")
    if codigo_saida == 2:
        return Resultado("falha", None, "tempo esgotado esperando a API")
    ultima_linha = erros.strip().splitlines()[-1] if erros.strip() else f"HTTPie saiu com código {codigo_saida}"
    return Resultado("falha", None, ultima_linha)


def executar(comando: list[str], rodar=subprocess.run) -> Resultado:
    """Roda o HTTPie. `rodar` existe para os testes trocarem o subprocesso por um falso."""
    try:
        processo = rodar(comando, capture_output=True, text=True, encoding="utf-8", errors="replace",
                         timeout=TEMPO_LIMITE_PROCESSO)
    except subprocess.TimeoutExpired:
        return Resultado("falha", None, f"o HTTPie não terminou em {TEMPO_LIMITE_PROCESSO} s")
    return interpretar(processo.returncode, processo.stdout or "", processo.stderr or "")


def _sem_chave(comando: list[str]) -> str:
    """O comando para o log, com a chave escondida."""
    return " ".join("X-API-Key:***" if parte.startswith("X-API-Key:") else parte for parte in comando)


_FINAL = {"leitura": "a", "alerta": "o"}   # concordância: leitura enviada, alerta enviado


def _rotulo(tabela: str, item) -> str:
    if tabela == "alerta":
        return f"alerta {item['id_origem']} ({item['tipo']}, {item['estado']})"
    return f"leitura {item['id_origem'][:8]} ({item['tipo']}/{item['lugar']})"


def enviar_pendentes(con, api_url: str, api_key: str, rodar=subprocess.run, limite: int = 50,
                     espera: Espera | None = None) -> dict[str, int]:
    """
    Envia até `limite` itens pendentes (primeiro os alertas, depois as leituras, cada grupo do mais antigo para o
    mais novo) e anota cada resultado no banco local. Para no primeiro que precisar ser tentado de novo (API fora do
    ar ou chave errada): os seguintes falhariam pelo mesmo motivo. Devolve quantos ficaram em cada situação.
    """
    itens = [("alerta", item) for item in banco_local.alertas_pendentes(con, limite)]
    itens += [("leitura", item) for item in banco_local.leituras_pendentes(con, limite)]
    feitas = {"enviada": 0, "rejeitada": 0, "configuracao": 0, "falha": 0}
    for tabela, item in itens[:limite]:
        if tabela == "alerta":
            comando = comando_alerta(api_url, api_key, item)
        else:
            comando = comando_leitura(api_url, api_key, item)
        resultado = executar(comando, rodar)
        feitas[resultado.situacao] += 1
        identificador = item[banco_local._TABELAS[tabela]]
        rotulo = _rotulo(tabela, item)

        if resultado.tentar_de_novo:
            segundos = espera.falhou() if espera else 0
            proxima = banco_local.instante(datetime.now(UTC) + timedelta(seconds=segundos))
            banco_local.registrar_resultado(con, tabela, identificador, "pendente", resultado.status_http,
                                            resultado.erro, proxima)
            if resultado.situacao == "configuracao":
                registro.error("chave de API recusada (HTTP %s): confira API_KEY no .env. Comando: %s",
                               resultado.status_http, _sem_chave(comando))
            else:
                registro.warning("%s não enviad%s: %s. Nova tentativa em %.0f s", rotulo, _FINAL[tabela], resultado.erro,
                                 segundos)
            break

        if espera:
            espera.funcionou()
        banco_local.registrar_resultado(con, tabela, identificador, resultado.situacao, resultado.status_http,
                                        resultado.erro)
        if resultado.situacao == "enviada":
            registro.info("%s enviad%s (HTTP %s)", rotulo, _FINAL[tabela], resultado.status_http)
        else:
            registro.warning("%s rejeitad%s (HTTP %s): %s", rotulo, _FINAL[tabela], resultado.status_http, resultado.erro)
    return feitas
