"""
Banco local do controlador (SQLite): o quarto deste hub, os sensores, as leituras e os alertas a enviar (outbox).

O esquema vem de sql/controlador_sqlite.sql (no contêiner, montado em /app/sql); este módulo só o executa ao abrir
o banco. Instantes em texto ISO 8601 UTC, 'AAAA-MM-DDTHH:MM:SSZ', o mesmo formato do JSON da API.

Cada leitura e cada alerta nasce 'pendente'. O envio (envio.py) anota o resultado de cada tentativa: 'enviada',
'rejeitada' ou, se a API estava fora do ar, continua 'pendente'. Um alerta que muda de estado (encerrado) volta a
'pendente', para a API receber a mudança.
"""

import sqlite3
import uuid
from datetime import UTC, datetime
from pathlib import Path

from .registros import Alerta, Leitura

# tabelas que têm colunas de envio, com a chave de cada uma. Nome de tabela não pode ser parâmetro de SQL: só
# entram no texto do comando os nomes desta lista (padrão da aula 6.1 para identificadores dinâmicos).
_TABELAS = {"leitura": "id_leitura", "alerta": "id_alerta"}


def instante(momento: datetime) -> str:
    """datetime → '2026-12-03T20:15:00Z' (UTC, sem fração de segundo)."""
    return momento.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def agora() -> str:
    return instante(datetime.now(UTC))


def abrir(caminho_banco: str | Path, caminho_ddl: str | Path) -> sqlite3.Connection:
    """Abre (ou cria) o banco e garante a estrutura. As chaves estrangeiras são ligadas em cada conexão."""
    con = sqlite3.connect(caminho_banco)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(Path(caminho_ddl).read_text(encoding="utf-8"))
    return con


def configurar(con: sqlite3.Connection, site: str, quarto: str, sensores) -> None:
    """
    Grava o quarto deste hub e garante os sensores (tipo, lugar, modelo). Pode rodar a cada partida.

    Um banco local já gravado para outro quarto é recusado: os pendentes seriam enviados com o quarto errado. Para
    trocar de quarto, apague o volume do controlador.
    """
    atual = con.execute("SELECT site, quarto FROM hub").fetchone()
    if atual and (atual["site"], atual["quarto"]) != (site, quarto):
        raise ValueError(f"o banco local é do quarto {atual['site']}/{atual['quarto']}, não de {site}/{quarto}")
    with con:
        if not atual:
            con.execute("INSERT INTO hub (id_hub, site, quarto) VALUES (1, ?, ?)", (site, quarto))
        con.executemany(
            "INSERT INTO sensor (tipo, lugar, modelo) VALUES (?, ?, ?) ON CONFLICT (tipo, lugar) DO NOTHING",
            sensores,
        )


def _inserir_leitura(con, leitura: Leitura) -> str:
    id_origem = str(uuid.uuid4())
    cursor = con.execute(
        """
        INSERT INTO leitura (id_origem, id_sensor, ocorrido_em, estado, valor)
        SELECT ?, id_sensor, ?, ?, ? FROM sensor WHERE tipo = ? AND lugar = ?
        """,
        (id_origem, instante(leitura.ocorrido_em), leitura.estado, leitura.valor, leitura.tipo, leitura.lugar),
    )
    if cursor.rowcount == 0:
        raise ValueError(f"sensor não configurado neste hub: {leitura.tipo}/{leitura.lugar}")
    return id_origem


def _gravar_alerta(con, alerta: Alerta) -> None:
    """Alerta novo entra pendente; mudança de estado de um alerta conhecido o devolve a pendente."""
    con.execute(
        """
        INSERT INTO alerta (id_origem, tipo, estado, inicio, fim, id_pulseira, detalhe)
        VALUES (:id_origem, :tipo, :estado, :inicio, :fim, :id_pulseira, :detalhe)
        ON CONFLICT (id_origem) DO UPDATE
           SET estado = excluded.estado, fim = excluded.fim, detalhe = coalesce(excluded.detalhe, detalhe),
               situacao = 'pendente', enviada_em = NULL, proxima_tentativa_em = NULL
         WHERE alerta.estado <> excluded.estado
        """,
        {"id_origem": alerta.id_origem, "tipo": alerta.tipo, "estado": alerta.estado,
         "inicio": instante(alerta.inicio), "fim": instante(alerta.fim) if alerta.fim else None,
         "id_pulseira": alerta.id_pulseira, "detalhe": alerta.detalhe},
    )


def gravar(con: sqlite3.Connection, leituras: list[Leitura], alertas: list[Alerta]) -> None:
    """Grava o resultado de um passo da simulação numa transação só."""
    with con:
        for leitura in leituras:
            _inserir_leitura(con, leitura)
        for alerta in alertas:
            _gravar_alerta(con, alerta)


def inserir_leitura(con: sqlite3.Connection, tipo: str, lugar: str, ocorrido_em: str,
                    estado: str | None = None, valor: float | None = None) -> str:
    """Grava uma leitura pendente do sensor (tipo, lugar) e devolve o id_origem (UUID) gerado para ela."""
    leitura = Leitura(tipo, lugar, datetime.fromisoformat(ocorrido_em), estado, valor)
    with con:
        return _inserir_leitura(con, leitura)


def leituras_pendentes(con: sqlite3.Connection, limite: int = 100) -> list[sqlite3.Row]:
    """Leituras ainda não confirmadas pela API, da mais antiga para a mais nova, com o quarto do hub."""
    return con.execute(
        """
        SELECT l.id_leitura, l.id_origem, h.site, h.quarto, s.tipo, s.lugar, l.ocorrido_em, l.estado, l.valor
          FROM leitura l
          JOIN sensor s USING (id_sensor)
         CROSS JOIN hub h
         WHERE l.situacao = 'pendente'
         ORDER BY l.id_leitura
         LIMIT ?
        """,
        (limite,),
    ).fetchall()


def alertas_pendentes(con: sqlite3.Connection, limite: int = 100) -> list[sqlite3.Row]:
    """Alertas novos ou com mudança ainda não confirmada pela API, do mais antigo para o mais novo."""
    return con.execute(
        """
        SELECT a.id_alerta, a.id_origem, h.site, h.quarto, a.tipo, a.estado, a.inicio, a.fim, a.id_pulseira,
               a.detalhe
          FROM alerta a
         CROSS JOIN hub h
         WHERE a.situacao = 'pendente'
         ORDER BY a.id_alerta
         LIMIT ?
        """,
        (limite,),
    ).fetchall()


def registrar_resultado(con: sqlite3.Connection, tabela: str, identificador: int, situacao: str,
                        status_http: int | None, erro: str | None, proxima_tentativa_em: str | None = None) -> None:
    """
    Anota o resultado de uma tentativa de envio de uma leitura ou de um alerta. `situacao`: 'enviada',
    'rejeitada' ou 'pendente' (falhou e será tentada de novo a partir de `proxima_tentativa_em`).
    """
    chave = _TABELAS[tabela]
    with con:
        con.execute(
            f"""
            UPDATE {tabela}
               SET situacao = :situacao, tentativas = tentativas + 1, status_http = :status, ultimo_erro = :erro,
                   enviada_em = CASE WHEN :situacao = 'enviada' THEN :agora END,
                   proxima_tentativa_em = :proxima
             WHERE {chave} = :id
            """,
            {"situacao": situacao, "status": status_http, "erro": erro, "agora": agora(),
             "proxima": proxima_tentativa_em, "id": identificador},
        )


def contagem(con: sqlite3.Connection, tabela: str = "leitura") -> dict[str, int]:
    """Quantas linhas da tabela há em cada situação."""
    _TABELAS[tabela]   # só tabelas conhecidas
    linhas = con.execute(f"SELECT situacao, count(*) AS n FROM {tabela} GROUP BY situacao").fetchall()
    return {"pendente": 0, "enviada": 0, "rejeitada": 0} | {linha["situacao"]: linha["n"] for linha in linhas}


def total_alertas(con: sqlite3.Connection) -> int:
    """Quantos alertas o hub já gerou (continua a numeração '<pulseira>-<seq>' depois de reiniciar)."""
    return con.execute("SELECT count(*) FROM alerta").fetchone()[0]


def vazio(con: sqlite3.Connection) -> bool:
    """Ainda não há nenhuma leitura (o histórico fictício só é gerado num banco novo)."""
    return con.execute("SELECT 1 FROM leitura LIMIT 1").fetchone() is None
