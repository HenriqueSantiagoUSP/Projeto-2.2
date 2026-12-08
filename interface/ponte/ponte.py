"""
Ponte MQTT -> banco relacional: assina os alertas e os estados dos sensores de todos os quartos e os entrega à
API REST do banco relacional (interface/banco, a parte que roda do trabalho de Fundamentos de Software), que grava
no PostgreSQL.

É o controlador daquele trabalho com outra entrada: no lugar da simulação, as mensagens do MQTT. Do controlador vêm
o banco local (hub/banco_local.py: SQLite como fila de envio, um arquivo por quarto) e o envio (hub/envio.py: HTTPie,
rejeição definitiva dos 4xx e espera crescente quando a API está fora do ar). Assim, nada se perde com a API parada,
e a sessão MQTT persistente cobre a ponte parada.

    tópico                               vira (docs/protocolo.md §1)
    idoso/<site>/<quarto>/porta/<id>     leitura porta, lugar = <id>
    idoso/<site>/<quarto>/presenca       leitura presenca, lugar = quarto
    idoso/<site>/<quarto>/temperatura    leitura temperatura, lugar = quarto
    idoso/<site>/<quarto>/alerta         alerta (id, tipo, estado; início no ativo, fim no encerramento)

Variáveis de ambiente:
    MQTT_HOST, MQTT_PORT, MQTT_USER, MQTT_PASSWORD   broker (usuário ponte, só leitura)
    API_URL, API_KEY     a API do banco (chave do papel controlador: só POST /leituras e /alertas)
    PASTA_DADOS          onde ficam os SQLite dos quartos (padrão /data, no volume)
    CAMINHO_DDL          estrutura do SQLite (padrão /app/sql/controlador_sqlite.sql)
"""

import json
import logging
import os
import queue
import re
import signal
import sqlite3
import sys
import time
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

# No contêiner, o pacote hub (a fila de envio, de interface/banco/hub) está ao lado deste arquivo. No PC, vem de lá.
_AQUI = Path(__file__).resolve().parent
if not (_AQUI / "hub").is_dir():
    sys.path.insert(0, str(_AQUI.parent / "banco"))

registro = logging.getLogger("ponte")

TOPICOS = [
    "idoso/+/+/alerta",
    "idoso/+/+/porta/+",
    "idoso/+/+/presenca",
    "idoso/+/+/temperatura",
]

# Valores do protocolo (docs/protocolo.md §1), os mesmos do CHECK do PostgreSQL (banco/sql/api_postgres.sql).
TIPOS_ALERTA = {"queda", "ajuda", "saida_noturna", "banheiro_prolongado", "inatividade", "temperatura",
                "pulseira_offline", "bateria_baixa"}
ESTADOS_ALERTA = {"ativo", "resolvido", "cancelado"}
ESTADOS_LEITURA = {"porta": {"aberta", "fechada"}, "presenca": {"detectada", "livre"}}
FAIXA_TEMPERATURA = (-40.0, 125.0)      # a do LM35, a mesma que a API aceita

# Os sensores de um quarto: os do hub do projeto, os mesmos do cadastro inicial da API
# (banco/api/servidor/cadastro_inicial.py, SENSORES). Uma porta com outro nome entra quando aparecer.
SENSORES = [
    ("porta", "quarto", "MC-38"),
    ("porta", "banheiro", "MC-38"),
    ("presenca", "quarto", "HC-SR501"),
    ("temperatura", "quarto", "LM35DZ"),
]
MODELOS = {"porta": "MC-38", "presenca": "HC-SR501", "temperatura": "LM35DZ"}

NOME = re.compile(r"^[a-z0-9_]+$")          # site, quarto e lugar, como a API exige
PULSEIRA = re.compile(r"^pulseira/([0-9a-f]{6})$")

ENVIO_S = 2.0          # entre rodadas de envio
LIMITE_POR_RODADA = 50


class Ignorada(ValueError):
    """Mensagem que não vira leitura nem alerta (tópico desconhecido, payload estragado, valor fora da lista)."""


@dataclass(frozen=True)
class Leitura:
    site: str
    quarto: str
    tipo: str
    lugar: str
    ocorrido_em: datetime
    estado: str | None = None
    valor: float | None = None


@dataclass(frozen=True)
class AlertaRecebido:
    site: str
    quarto: str
    id_origem: str
    tipo: str
    estado: str
    instante: datetime          # o início, no ativo; o fim, no resolvido ou cancelado
    id_pulseira: str | None
    detalhe: str | None


def instante_de(ts, recebido_em: datetime) -> datetime:
    """O `ts` do payload (ms desde 1970, UTC) em segundos inteiros; sem ele (placa sem hora), a hora de chegada."""
    if ts is None:
        momento = recebido_em
    elif isinstance(ts, bool) or not isinstance(ts, (int, float)):
        raise Ignorada(f"ts inválido: {ts!r}")
    else:
        try:
            momento = datetime.fromtimestamp(ts / 1000, UTC)
        except (OverflowError, OSError, ValueError) as e:
            raise Ignorada(f"ts fora da faixa: {ts!r}") from e
    return momento.astimezone(UTC).replace(microsecond=0)


def mapear(topico: str, payload: bytes, recebido_em: datetime) -> Leitura | AlertaRecebido:
    """Traduz uma mensagem do MQTT para o que a API recebe. Levanta Ignorada para o que não serve."""
    partes = topico.split("/")
    if len(partes) < 4 or partes[0] != "idoso":
        raise Ignorada(f"tópico fora do formato idoso/<site>/<quarto>/...: {topico}")
    site, quarto, assunto = partes[1], partes[2], partes[3:]
    if not NOME.match(site) or not NOME.match(quarto):
        raise Ignorada(f"site ou quarto com caracteres que a API não aceita: {topico}")
    try:
        dados = json.loads(payload)
    except (ValueError, UnicodeDecodeError) as e:
        raise Ignorada(f"payload não é JSON: {topico}") from e
    if not isinstance(dados, dict):
        raise Ignorada(f"payload não é um objeto JSON: {topico}")
    momento = instante_de(dados.get("ts"), recebido_em)

    if assunto == ["alerta"]:
        return _alerta(site, quarto, dados, momento)
    if len(assunto) == 2 and assunto[0] == "porta":
        return _leitura_de_estado(site, quarto, "porta", assunto[1], dados, momento)
    if assunto == ["presenca"]:
        return _leitura_de_estado(site, quarto, "presenca", "quarto", dados, momento)
    if assunto == ["temperatura"]:
        valor = dados.get("valor")
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise Ignorada(f"temperatura sem valor numérico: {topico}")
        if not FAIXA_TEMPERATURA[0] <= valor <= FAIXA_TEMPERATURA[1]:
            raise Ignorada(f"temperatura fora da faixa do LM35: {valor}")
        return Leitura(site, quarto, "temperatura", "quarto", momento, valor=float(valor))
    raise Ignorada(f"tópico que a ponte não guarda: {topico}")


def _leitura_de_estado(site, quarto, tipo, lugar, dados, momento) -> Leitura:
    if not NOME.match(lugar):
        raise Ignorada(f"nome de {tipo} com caracteres que a API não aceita: {lugar}")
    estado = dados.get("estado")
    if estado not in ESTADOS_LEITURA[tipo]:
        raise Ignorada(f"estado de {tipo} desconhecido: {estado!r}")
    return Leitura(site, quarto, tipo, lugar, momento, estado=estado)


def _alerta(site, quarto, dados, momento) -> AlertaRecebido:
    id_origem, tipo, estado = dados.get("id"), dados.get("tipo"), dados.get("estado")
    if not isinstance(id_origem, str) or not id_origem:
        raise Ignorada("alerta sem id")
    if tipo not in TIPOS_ALERTA:
        raise Ignorada(f"tipo de alerta desconhecido: {tipo!r}")
    if estado not in ESTADOS_ALERTA:
        raise Ignorada(f"estado de alerta desconhecido: {estado!r}")
    origem = dados.get("origem")
    casou = PULSEIRA.match(origem) if isinstance(origem, str) else None
    detalhe = dados.get("detalhe")
    # O detalhe vai como JSON em texto: a coluna é TEXT, e o painel o lê com ::jsonb (a P(queda), por exemplo).
    texto = json.dumps(detalhe, ensure_ascii=False, separators=(",", ":")) if detalhe else None
    return AlertaRecebido(site, quarto, id_origem, tipo, estado, momento, casou.group(1) if casou else None, texto)


# --------------------------------------------------------------------------------------------------------------
# Gravação no banco local (um SQLite por quarto), com o código do controlador
# --------------------------------------------------------------------------------------------------------------

class Quartos:
    """Os bancos locais abertos, um por (site, quarto)."""

    def __init__(self, pasta: str | Path, ddl: str | Path):
        self.pasta = Path(pasta)
        self.ddl = ddl
        self.abertos: dict[tuple[str, str], sqlite3.Connection] = {}

    def banco(self, site: str, quarto: str) -> sqlite3.Connection:
        from hub import banco_local

        chave = (site, quarto)
        if chave not in self.abertos:
            con = banco_local.abrir(self.pasta / f"{site}__{quarto}.db", self.ddl)
            banco_local.configurar(con, site, quarto, SENSORES)
            self.abertos[chave] = con
            registro.info("quarto %s/%s: banco local aberto", site, quarto)
        return self.abertos[chave]

    def abrir_existentes(self) -> None:
        """Na partida, reabre os quartos que já têm banco, para o envio retomar o que ficou pendente."""
        for arquivo in sorted(self.pasta.glob("*__*.db")):
            site, _, quarto = arquivo.stem.partition("__")
            if NOME.match(site) and NOME.match(quarto):
                self.banco(site, quarto)


def _ja_gravada(con: sqlite3.Connection, leitura: Leitura, retida: bool) -> bool:
    """
    A mesma leitura já está no banco local? O QoS 1 pode entregar uma mensagem duas vezes, e o broker reenvia as
    retidas a cada nova assinatura (a ponte reconectou). Sem `ts` (placa sem hora), a reentrega de uma retida ganha
    outra hora de chegada: aí vale comparar com a última leitura do sensor.
    """
    from hub import banco_local

    igual = con.execute(
        """
        SELECT 1 FROM leitura l JOIN sensor s USING (id_sensor)
         WHERE s.tipo = ? AND s.lugar = ? AND l.ocorrido_em = ? AND l.estado IS ? AND l.valor IS ?
        """,
        (leitura.tipo, leitura.lugar, banco_local.instante(leitura.ocorrido_em), leitura.estado, leitura.valor),
    ).fetchone()
    if igual or not retida:
        return igual is not None
    ultima = con.execute(
        """
        SELECT l.estado, l.valor FROM leitura l JOIN sensor s USING (id_sensor)
         WHERE s.tipo = ? AND s.lugar = ? ORDER BY l.id_leitura DESC LIMIT 1
        """,
        (leitura.tipo, leitura.lugar),
    ).fetchone()
    return ultima is not None and (ultima["estado"], ultima["valor"]) == (leitura.estado, leitura.valor)


def gravar(quartos: Quartos, item: Leitura | AlertaRecebido, retida: bool = False) -> bool:
    """Grava no banco local do quarto, como pendente. Devolve False se era repetida."""
    from hub import banco_local
    from hub.registros import Alerta

    con = quartos.banco(item.site, item.quarto)
    if isinstance(item, Leitura):
        if item.tipo == "porta" and item.lugar not in {lugar for tipo, lugar, _ in SENSORES if tipo == "porta"}:
            banco_local.configurar(con, item.site, item.quarto, [("porta", item.lugar, MODELOS["porta"])])
        if _ja_gravada(con, item, retida):
            return False
        banco_local.inserir_leitura(con, item.tipo, item.lugar, banco_local.instante(item.ocorrido_em),
                                    item.estado, item.valor)
        return True

    # Alerta: o upsert do controlador guarda o início do primeiro aviso e, no encerramento, muda só o estado e o
    # fim. Um encerramento sem o ativo antes (a ponte não estava assinada) entra com início = fim.
    encerrado = item.estado != "ativo"
    antes = con.execute("SELECT estado FROM alerta WHERE id_origem = ?", (item.id_origem,)).fetchone()
    if antes is not None and antes["estado"] == item.estado:
        return False
    alerta = Alerta(item.id_origem, item.tipo, item.estado, item.instante, item.instante if encerrado else None,
                    item.id_pulseira, item.detalhe)
    banco_local.gravar(con, [], [alerta])
    return True


def enviar(quartos: Quartos, api_url: str, api_key: str, espera) -> None:
    """Uma rodada de envio em cada quarto. A espera é uma só: se a API caiu, ela caiu para todos."""
    from hub import envio

    for con in quartos.abertos.values():
        if not espera.pode_enviar():
            return
        envio.enviar_pendentes(con, api_url, api_key, limite=LIMITE_POR_RODADA, espera=espera)


# --------------------------------------------------------------------------------------------------------------
# Laço
# --------------------------------------------------------------------------------------------------------------

def novo_cliente(mqtt):
    """Sessão persistente, como o notificador: com a ponte parada, o broker guarda os alertas (QoS 1) para ela."""
    return mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="ponte", clean_session=False)


def main() -> int:
    import paho.mqtt.client as mqtt
    from hub import envio

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    api_url = os.environ.get("API_URL", "http://api:5000")
    api_key = os.environ.get("API_KEY", "")
    if not api_key:
        registro.error("defina API_KEY (a chave do papel controlador da API do banco)")
        return 2
    # no contêiner o processo é o PID 1, que ignora o SIGTERM sem tratador
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))

    pasta = Path(os.environ.get("PASTA_DADOS", "/data"))
    pasta.mkdir(parents=True, exist_ok=True)
    quartos = Quartos(pasta, os.environ.get("CAMINHO_DDL", "/app/sql/controlador_sqlite.sql"))
    quartos.abrir_existentes()
    espera = envio.Espera()
    chegadas: queue.Queue = queue.Queue()

    cliente = novo_cliente(mqtt)
    cliente.username_pw_set(os.environ.get("MQTT_USER", "ponte"), os.environ.get("MQTT_PASSWORD", ""))

    def ao_conectar(cli, userdata, flags, reason_code, properties):
        if reason_code.is_failure:
            registro.warning("broker recusou a conexão: %s", reason_code)
            return
        registro.info("conectada ao broker; assinando %s", ", ".join(TOPICOS))
        cli.subscribe([(topico, 1) for topico in TOPICOS])

    def ao_receber(cli, userdata, msg):
        # só enfileira: o SQLite fica todo na thread principal
        chegadas.put((msg.topic, msg.payload, bool(msg.retain), datetime.now(UTC)))

    cliente.on_connect = ao_conectar
    cliente.on_message = ao_receber
    cliente.connect_async(os.environ.get("MQTT_HOST", "mosquitto"), int(os.environ.get("MQTT_PORT", "1883")), 30)
    cliente.loop_start()
    registro.info("ponte no ar: API em %s, bancos locais em %s", api_url, pasta)

    proximo_envio = 0.0
    while True:
        try:
            topico, payload, retida, recebido_em = chegadas.get(timeout=0.5)
            try:
                item = mapear(topico, payload, recebido_em)
                if gravar(quartos, item, retida):
                    registro.info("%s: guardado para envio", topico)
            except Ignorada as e:
                registro.warning("mensagem ignorada: %s", e)
            except (sqlite3.Error, ValueError) as e:     # ValueError: banco local recusou (sensor, CHECK)
                registro.warning("mensagem de %s não guardada: %s", topico, e)
        except queue.Empty:
            pass
        if time.monotonic() >= proximo_envio:
            if espera.pode_enviar():
                enviar(quartos, api_url, api_key, espera)
            proximo_envio = time.monotonic() + ENVIO_S


if __name__ == "__main__":
    sys.exit(main())
