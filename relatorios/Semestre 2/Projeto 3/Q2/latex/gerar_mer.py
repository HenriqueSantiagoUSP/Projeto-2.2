"""
Gera os MER da Seção 12 a partir do DDL do submódulo: diagramas/mer_postgres.tex (o banco relacional) e
diagramas/mer_sqlite.tex (a fila de envio da ponte, que é o banco local do controlador).

O banco vem do repositório de Fundamentos de Software (submódulo interface/banco). O gerador de lá
(relatorio/gerar_mer.py) lê os CREATE TABLE e desenha o TikZ; aqui ele é reaproveitado sem mudança, com dois
ajustes:
- a seta pulseira -> idoso, que em linha reta passaria por cima da tabela alerta, contorna-a pela direita e entra em
  idoso pela esquerda, acima da seta que vem de alerta;
- as tabelas do SQLite ficam mais afastadas: este relatório é em 12pt (o de lá, em 10pt), a letra das tabelas fica
  maior, e leitura e alerta se sobreporiam nas posições de lá.

Uso, da raiz do repositório (precisa do submódulo: git submodule update --init):
    python "relatorios/Semestre 2/Projeto 3/Q2/latex/gerar_mer.py"
"""

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BANCO = AQUI.parents[4] / "interface" / "banco"
sys.path.insert(0, str(BANCO / "relatorio"))

import gerar_mer  # noqa: E402  (o gerador do submódulo)

CAMINHOS = dict(gerar_mer.CAMINHOS_POSTGRES)
CAMINHOS[("pulseira", "idoso")] = "(pulseira.east) -- ++(0.9,0) |- ([yshift=6pt]idoso.west)"

LAYOUT_SQLITE = {"hub": (1.9, 0.0), "sensor": (5.7, 0.0), "leitura": (10.7, 0.0), "alerta": (16.6, 0.0)}


def gravar(nome: str, tikz: str) -> None:
    tikz = tikz.replace("% Gerado por relatorio/gerar_mer.py a partir de sql/: não edite à mão.",
                        "% Gerado por gerar_mer.py (esta pasta) a partir de interface/banco/sql/: não edite à mão.")
    destino = AQUI / "diagramas" / nome
    with open(destino, "w", encoding="utf-8", newline="\n") as arquivo:
        arquivo.write(tikz)
    print(destino.relative_to(AQUI))


def main() -> None:
    postgres = gerar_mer.ler_tabelas(BANCO / "sql" / "api_postgres.sql")
    sqlite = gerar_mer.ler_tabelas(BANCO / "sql" / "controlador_sqlite.sql")
    assert set(postgres) == set(gerar_mer.LAYOUT_POSTGRES), "tabela nova no PostgreSQL: posicione no submódulo"
    assert set(sqlite) == set(LAYOUT_SQLITE), "tabela nova no SQLite: posicione em LAYOUT_SQLITE"
    gravar("mer_postgres.tex", gerar_mer.gerar_tikz(postgres, gerar_mer.LAYOUT_POSTGRES, CAMINHOS))
    gravar("mer_sqlite.tex", gerar_mer.gerar_tikz(sqlite, LAYOUT_SQLITE))


if __name__ == "__main__":
    main()
