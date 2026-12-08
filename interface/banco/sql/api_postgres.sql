-- Estrutura do banco da API (PostgreSQL 17).
--
-- Executado pelo contêiner db no primeiro start (montado em /docker-entrypoint-initdb.d) e pelos testes de
-- integração. Pode rodar de novo sem erro (IF NOT EXISTS), mas não altera tabelas que já existem.
--
-- Porte do esquema da tarefa python sql (SQLite) para o PostgreSQL. MER e descrição em docs/banco.md; o porquê de
-- cada escolha em docs/decisoes.md. Convenções:
--   - ids gerados pelo banco: GENERATED ALWAYS AS IDENTITY, devolvidos com INSERT ... RETURNING;
--   - ids que vêm de fora (MAC da pulseira, site da ILPI, código do quarto, id do alerta no hub): TEXT;
--   - datas: DATE; instantes: TIMESTAMPTZ (a API grava e devolve em UTC);
--   - domínios pequenos (tipo, estado): CHECK com a lista de valores, os mesmos do protocolo do projeto integrativo.

BEGIN;

CREATE TABLE IF NOT EXISTS ilpi (
    id_ilpi  INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome     TEXT NOT NULL,
    site     TEXT NOT NULL UNIQUE CHECK (site ~ '^[a-z0-9_]+$'),     -- identificador curto, ex.: 'butanta'
    endereco TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS cuidador (
    id_cuidador INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_ilpi     INTEGER NOT NULL REFERENCES ilpi (id_ilpi),
    nome        TEXT NOT NULL,
    telegram_id TEXT UNIQUE                                        -- identificador, não número: fica TEXT
);

CREATE TABLE IF NOT EXISTS quarto (
    id_quarto  INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_ilpi    INTEGER NOT NULL REFERENCES ilpi (id_ilpi),
    codigo     TEXT NOT NULL CHECK (codigo ~ '^[a-z0-9_]+$'),     -- ex.: 'quarto101'
    capacidade INTEGER NOT NULL DEFAULT 1 CHECK (capacidade > 0),
    UNIQUE (id_ilpi, codigo)                                       -- duas ILPIs podem ter um 'quarto101'
);

CREATE TABLE IF NOT EXISTS idoso (
    id_idoso        INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome            TEXT NOT NULL,
    data_nascimento DATE NOT NULL,
    id_quarto       INTEGER REFERENCES quarto (id_quarto)          -- quarto atual (NULL: sem quarto)
);

CREATE TABLE IF NOT EXISTS pulseira (
    id_pulseira TEXT PRIMARY KEY CHECK (id_pulseira ~ '^[0-9a-f]{6}$'),          -- 3 últimos bytes do MAC
    id_idoso    INTEGER UNIQUE REFERENCES idoso (id_idoso) ON DELETE SET NULL   -- NULL: pulseira reserva
);

CREATE TABLE IF NOT EXISTS sensor (
    id_sensor INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_quarto INTEGER NOT NULL REFERENCES quarto (id_quarto),
    tipo      TEXT NOT NULL CHECK (tipo IN ('porta', 'presenca', 'temperatura')),
    lugar     TEXT NOT NULL CHECK (lugar ~ '^[a-z0-9_]+$'),       -- ex.: porta do 'quarto' ou do 'banheiro'
    modelo    TEXT NOT NULL,                                       -- MC-38, HC-SR501, LM35DZ
    UNIQUE (id_quarto, tipo, lugar)                                -- chave natural usada pelo controlador
);

CREATE TABLE IF NOT EXISTS leitura (
    id_leitura  BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_origem   UUID NOT NULL UNIQUE DEFAULT gen_random_uuid(),   -- gerado no controlador: deduplica reenvios
    id_sensor   INTEGER NOT NULL REFERENCES sensor (id_sensor) ON DELETE CASCADE,
    ocorrido_em TIMESTAMPTZ NOT NULL,                              -- quando o sensor leu
    recebido_em TIMESTAMPTZ NOT NULL DEFAULT now(),                -- quando a API gravou
    estado      TEXT CHECK (estado IN ('aberta', 'fechada', 'detectada', 'livre')),   -- porta e presença
    valor       DOUBLE PRECISION,                                  -- temperatura em °C
    CHECK ((estado IS NULL) <> (valor IS NULL))                    -- exatamente um dos dois
);

CREATE TABLE IF NOT EXISTS historico_quarto (
    id_registro  INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_idoso     INTEGER NOT NULL REFERENCES idoso (id_idoso) ON DELETE CASCADE,
    id_quarto    INTEGER NOT NULL REFERENCES quarto (id_quarto),
    data_entrada DATE NOT NULL,
    data_saida   DATE,                                             -- NULL: ainda está no quarto
    CHECK (data_saida IS NULL OR data_saida >= data_entrada)
);

CREATE TABLE IF NOT EXISTS alerta (
    id_alerta     INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_origem     TEXT NOT NULL,              -- id do alerta no hub, ex.: 'a1b2c3-17' ou 'temperatura-1764792900'
    id_quarto     INTEGER NOT NULL REFERENCES quarto (id_quarto),
    tipo          TEXT NOT NULL CHECK (tipo IN ('queda', 'ajuda', 'saida_noturna', 'banheiro_prolongado',
                      'inatividade', 'temperatura', 'pulseira_offline', 'bateria_baixa')),
    estado        TEXT NOT NULL DEFAULT 'ativo' CHECK (estado IN ('ativo', 'resolvido', 'cancelado')),
    inicio        TIMESTAMPTZ NOT NULL,
    fim           TIMESTAMPTZ,                                     -- NULL: alerta em aberto
    detalhe       TEXT,
    id_idoso      INTEGER REFERENCES idoso (id_idoso) ON DELETE SET NULL,
    id_pulseira   TEXT REFERENCES pulseira (id_pulseira) ON DELETE SET NULL,
    id_cuidador   INTEGER REFERENCES cuidador (id_cuidador) ON DELETE SET NULL,   -- quem atendeu
    recebido_em   TIMESTAMPTZ NOT NULL DEFAULT now(),
    atualizado_em TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (id_quarto, id_origem),            -- 'temperatura-<ts>' pode se repetir em outro quarto
    CHECK ((estado = 'ativo') = (fim IS NULL)),
    CHECK (fim IS NULL OR fim >= inicio)
);

-- índices
CREATE INDEX IF NOT EXISTS idx_leitura_sensor_tempo ON leitura (id_sensor, ocorrido_em);
CREATE INDEX IF NOT EXISTS idx_alerta_quarto_inicio ON alerta (id_quarto, inicio);
CREATE UNIQUE INDEX IF NOT EXISTS idx_historico_quarto_atual
    ON historico_quarto (id_idoso) WHERE data_saida IS NULL;      -- no máximo uma estadia aberta por idoso

COMMIT;
