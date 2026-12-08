"""
Gera os MER da seção do banco relacional (secoes/11b_banco.tex) a partir dos DDLs de interface/banco/sql/: diagramas/mer_postgres.tex (o banco relacional)
e diagramas/mer_sqlite.tex (a fila de envio de cada quarto na ponte). O desenho não tem como divergir do esquema.

Notação do diagrama de esquema: uma caixa por tabela; a chave primária sublinhada; uma seta de cada chave
estrangeira para a tabela referenciada. Marcas: PK (chave primária), FK (chave estrangeira), UK (única), U1 (única
em conjunto com outra coluna marcada U1), N (aceita nulo).

A leitura do DDL e o desenho vêm do gerador do relatório de Fundamentos de Software (de onde veio o banco), com as
posições próprias deste relatório:
- a seta pulseira -> idoso, que em linha reta passaria por cima da tabela alerta, sobe pelo meio do vão entre alerta
  e idoso e entra em idoso pela esquerda, acima da seta que vem de alerta; a seta historico_quarto -> quarto sobe
  pelo meio do vão entre idoso e leitura (os dois caminhos usam a calc do TikZ, carregada no main.tex);
- as tabelas do SQLite ficam mais afastadas: este relatório é em 12pt, a letra das tabelas fica maior, e leitura e
  alerta se sobreporiam.

Uso, da raiz do repositório:
    python "relatorios/Semestre 2/Projeto 3/Final/relatorio/gerar_mer.py"
"""

import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SQL = AQUI.parents[4] / "interface" / "banco" / "sql"

# posição (x, y) do canto superior de cada caixa, em cm, e as setas que precisam de caminho próprio
LAYOUT_POSTGRES = {
    "ilpi": (8.4, 0.0), "cuidador": (2.6, -2.4), "quarto": (8.4, -2.4), "sensor": (14.2, -2.4),
    "alerta": (2.6, -5.2), "idoso": (8.4, -5.4), "leitura": (14.2, -5.4),
    "historico_quarto": (8.4, -8.4), "pulseira": (2.6, -10.6),
}
CAMINHOS_POSTGRES = {
    # historico_quarto -> quarto sobe pelo meio do vão entre idoso e leitura e entra em quarto pela direita, embaixo,
    # longe da seta que vem de sensor
    ("historico_quarto", "quarto"): (r"($(idoso.east)!0.5!(leitura.west)$) coordinate (vao_direita) "
                                     r"(historico_quarto.east) -- (historico_quarto.east -| vao_direita) "
                                     r"|- ([yshift=5pt]quarto.south east)"),
    # pulseira -> idoso sobe pelo meio do vão entre alerta e idoso e entra em idoso pela esquerda, com um trecho
    # horizontal antes da ponta, acima da seta que vem de alerta
    ("pulseira", "idoso"): (r"($(alerta.east)!0.5!(idoso.west)$) coordinate (vao_esquerda) "
                            r"(pulseira.east) -- (pulseira.east -| vao_esquerda) |- ([yshift=6pt]idoso.west)"),
}
LAYOUT_SQLITE = {"hub": (1.9, 0.0), "sensor": (5.7, 0.0), "leitura": (10.7, 0.0), "alerta": (16.6, 0.0)}


def ler_tabelas(caminho: Path) -> dict[str, list[dict]]:
    """{tabela: [{nome, tipo, marcas, referencia}]} a partir de um arquivo de CREATE TABLE."""
    texto = caminho.read_text(encoding="utf-8")
    tabelas = {}
    for nome, corpo in re.findall(r"CREATE TABLE IF NOT EXISTS (\w+) \((.*?)\n\)", texto, re.DOTALL):
        colunas, unicas_juntas = [], []
        for linha in corpo.splitlines():
            linha = linha.split("--")[0].strip().rstrip(",")
            if linha.startswith("UNIQUE"):
                unicas_juntas += re.findall(r"\w+", linha[len("UNIQUE"):])
                continue
            coluna = re.match(r"([a-z_]+)\s+(DOUBLE PRECISION|[A-Z]+)\b(.*)", linha)
            if not coluna:
                continue                                   # CHECK da tabela ou continuação de uma linha
            nome_coluna, tipo, resto = coluna.groups()
            marcas = []
            if "PRIMARY KEY" in resto:
                marcas.append("PK")
            if "REFERENCES" in resto:
                marcas.append("FK")
            if re.search(r"\bUNIQUE\b", resto):
                marcas.append("UK")
            if "NOT NULL" not in resto and "PRIMARY KEY" not in resto:
                marcas.append("N")
            referencia = re.search(r"REFERENCES (\w+)", resto)
            colunas.append({"nome": nome_coluna, "tipo": tipo.lower(), "marcas": marcas,
                            "referencia": referencia.group(1) if referencia else None})
        for coluna in colunas:
            if coluna["nome"] in unicas_juntas:
                coluna["marcas"].insert(0 if "PK" not in coluna["marcas"] else 1, "U1")
        tabelas[nome] = colunas
    return tabelas


def _tex(texto: str) -> str:
    return texto.replace("_", r"\_")


def gerar_tikz(tabelas: dict[str, list[dict]], layout: dict, caminhos: dict | None = None) -> str:
    caminhos = caminhos or {}
    linhas = [
        "% Gerado por gerar_mer.py (esta pasta) a partir de interface/banco/sql/: não edite à mão.",
        (r"\begin{tikzpicture}[tabela/.style={draw, rectangle, inner sep=1.5pt, anchor=north, fill=white,"
         r" font=\scriptsize}, fk/.style={-{Stealth[length=4pt]}, draw=black!55, thin}]"),
    ]
    for nome, (x, y) in layout.items():
        corpo = [r"\multicolumn{3}{c}{\textbf{" + _tex(nome) + r"}}\\ \hline"]
        for coluna in tabelas[nome]:
            nome_coluna = _tex(coluna["nome"])
            if "PK" in coluna["marcas"]:
                nome_coluna = r"\underline{" + nome_coluna + "}"
            corpo.append(f"{nome_coluna} & {coluna['tipo']} & {', '.join(coluna['marcas'])}" + r"\\")
        linhas.append(rf"\node[tabela] ({nome}) at ({x},{y}) {{\begin{{tabular}}{{@{{}}l l l@{{}}}}"
                      + " ".join(corpo) + r"\end{tabular}};")
    for nome in layout:
        for coluna in tabelas[nome]:
            alvo = coluna["referencia"]
            if alvo and alvo in layout:
                caminho = caminhos.get((nome, alvo), f"({nome}) -- ({alvo})")
                linhas.append(rf"\draw[fk] {caminho};")
    linhas.append(r"\end{tikzpicture}")
    return "\n".join(linhas) + "\n"


def gravar(nome: str, tikz: str) -> None:
    destino = AQUI / "diagramas" / nome
    with open(destino, "w", encoding="utf-8", newline="\n") as arquivo:
        arquivo.write(tikz)
    print(destino.relative_to(AQUI))


def main() -> None:
    postgres = ler_tabelas(SQL / "api_postgres.sql")
    sqlite = ler_tabelas(SQL / "controlador_sqlite.sql")
    assert set(postgres) == set(LAYOUT_POSTGRES), "tabela nova no PostgreSQL: posicione em LAYOUT_POSTGRES"
    assert set(sqlite) == set(LAYOUT_SQLITE), "tabela nova no SQLite: posicione em LAYOUT_SQLITE"
    gravar("mer_postgres.tex", gerar_tikz(postgres, LAYOUT_POSTGRES, CAMINHOS_POSTGRES))
    gravar("mer_sqlite.tex", gerar_tikz(sqlite, LAYOUT_SQLITE))


if __name__ == "__main__":
    main()
