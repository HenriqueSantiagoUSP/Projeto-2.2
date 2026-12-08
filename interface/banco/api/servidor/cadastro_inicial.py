"""
Cadastro inicial (decisão D7): o necessário para os controladores do Compose terem onde gravar.

Idempotente: roda a cada subida da API (o Dockerfile roda `flask popular` antes do gunicorn) sem duplicar nada.
ILPIs, quartos, sensores e pulseiras usam ON CONFLICT na chave natural; os idosos, que não têm chave natural, só
são criados num quarto que ainda não tem ninguém.

- Os sensores de cada quarto são os mesmos que o controlador configura no banco local dele
  (controlador/hub/__main__.py, SENSORES).
- As pulseiras têm MACs fixos porque cada controlador precisa saber a do seu quarto (variável PULSEIRA no
  docker-compose.yml). Nomes e datas de nascimento dos idosos vêm do Faker, com semente fixa: o mesmo cadastro em
  toda máquina.

Cada ILPI ganha CUIDADORES_POR_ILPI cuidadores (só se ainda não tiver nenhum), com nome e id do Telegram do Faker:
são eles que resolvem os alertas pela API (POST /alertas/<id>/resolucao).
"""

from datetime import date

from faker import Faker
from psycopg import Connection
from psycopg.rows import tuple_row

SEMENTE = 42

ILPIS = [
    # nome, site, endereço (fictício)
    ("ILPI Butantã", "butanta", "Rua das Acácias, 120 - Butantã, São Paulo - SP"),
    ("Residencial Vila Sônia", "vila_sonia", "Avenida dos Ipês, 455 - Vila Sônia, São Paulo - SP"),
]

QUARTOS = {
    # site: [(código, capacidade, pulseiras dos residentes)]
    "butanta": [
        ("quarto101", 2, ["a1b2c3", "b2c3d4"]),
        ("quarto102", 1, ["d4e5f6"]),
    ],
    "vila_sonia": [            # sem controlador no Compose: só cadastro, para consultas e relatórios
        ("quarto201", 2, ["c3d4e5", "e5f6a7"]),
        ("quarto202", 1, ["f6a7b8"]),
    ],
}
CUIDADORES_POR_ILPI = 3

SENSORES = [
    # tipo, lugar, modelo: os do hub do projeto integrativo
    ("porta", "quarto", "MC-38"),
    ("porta", "banheiro", "MC-38"),
    ("presenca", "quarto", "HC-SR501"),
    ("temperatura", "quarto", "LM35DZ"),
]


def popular(con: Connection) -> dict:
    """Insere o que faltar e devolve quantas linhas novas entraram em cada tabela."""
    cur = con.cursor(row_factory=tuple_row)   # tuplas, venha a conexão do pool (dict_row) ou não
    fake = Faker("pt_BR")
    fake.seed_instance(SEMENTE)
    novos = {"ilpi": 0, "quarto": 0, "sensor": 0, "idoso": 0, "pulseira": 0, "cuidador": 0}

    for nome, site, endereco in ILPIS:
        novos["ilpi"] += cur.execute(
            "INSERT INTO ilpi (nome, site, endereco) VALUES (%s, %s, %s) ON CONFLICT (site) DO NOTHING",
            (nome, site, endereco),
        ).rowcount

    for site, quartos in QUARTOS.items():
        for codigo, capacidade, pulseiras in quartos:
            novos["quarto"] += cur.execute(
                """
                INSERT INTO quarto (id_ilpi, codigo, capacidade)
                SELECT id_ilpi, %s, %s FROM ilpi WHERE site = %s
                ON CONFLICT (id_ilpi, codigo) DO NOTHING
                """,
                (codigo, capacidade, site),
            ).rowcount
            id_quarto = cur.execute(
                "SELECT q.id_quarto FROM quarto q JOIN ilpi i USING (id_ilpi) WHERE i.site = %s AND q.codigo = %s",
                (site, codigo),
            ).fetchone()[0]

            for tipo, lugar, modelo in SENSORES:
                novos["sensor"] += cur.execute(
                    "INSERT INTO sensor (id_quarto, tipo, lugar, modelo) VALUES (%s, %s, %s, %s) "
                    "ON CONFLICT (id_quarto, tipo, lugar) DO NOTHING",
                    (id_quarto, tipo, lugar, modelo),
                ).rowcount

            # residentes: um por pulseira, só se o quarto ainda estiver vazio
            ocupado = cur.execute("SELECT 1 FROM idoso WHERE id_quarto = %s LIMIT 1", (id_quarto,)).fetchone()
            for id_pulseira in pulseiras:
                nome = fake.name()
                nascimento = fake.date_between(date(1926, 1, 1), date(1960, 12, 31))
                entrada = fake.date_between(date(2025, 1, 1), date(2026, 11, 30))
                if ocupado:
                    continue   # os sorteios acima acontecem mesmo assim: a sequência do Faker não muda
                id_idoso = cur.execute(
                    "INSERT INTO idoso (nome, data_nascimento, id_quarto) VALUES (%s, %s, %s) RETURNING id_idoso",
                    (nome, nascimento, id_quarto),
                ).fetchone()[0]
                cur.execute(
                    "INSERT INTO historico_quarto (id_idoso, id_quarto, data_entrada) VALUES (%s, %s, %s)",
                    (id_idoso, id_quarto, entrada),
                )
                novos["idoso"] += 1
                novos["pulseira"] += cur.execute(
                    "INSERT INTO pulseira (id_pulseira, id_idoso) VALUES (%s, %s) ON CONFLICT (id_pulseira) DO NOTHING",
                    (id_pulseira, id_idoso),
                ).rowcount

    # cuidadores: depois dos idosos, para não mudar a sequência do Faker dos nomes acima
    for _, site, _ in ILPIS:
        id_ilpi = cur.execute("SELECT id_ilpi FROM ilpi WHERE site = %s", (site,)).fetchone()[0]
        tem_cuidador = cur.execute("SELECT 1 FROM cuidador WHERE id_ilpi = %s LIMIT 1", (id_ilpi,)).fetchone()
        for _ in range(CUIDADORES_POR_ILPI):
            nome, telegram_id = fake.name(), fake.numerify("#########")
            if tem_cuidador:
                continue
            novos["cuidador"] += cur.execute(
                "INSERT INTO cuidador (id_ilpi, nome, telegram_id) VALUES (%s, %s, %s) "
                "ON CONFLICT (telegram_id) DO NOTHING",
                (id_ilpi, nome, telegram_id),
            ).rowcount
    return novos
