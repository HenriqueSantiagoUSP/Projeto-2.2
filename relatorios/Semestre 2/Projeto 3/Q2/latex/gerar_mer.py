"""
Gera diagramas/mer_postgres.tex, o MER do banco relacional (Seção 12), a partir do DDL do submódulo.

O banco vem do repositório de Fundamentos de Software (submódulo interface/banco). O gerador de lá
(relatorio/gerar_mer.py) lê os CREATE TABLE e desenha o TikZ; aqui ele é reaproveitado sem mudança, só com um
caminho a mais: a seta pulseira -> idoso, que em linha reta passaria por cima da tabela alerta, contorna-a pela
direita e entra em idoso pela esquerda, acima da seta que vem de alerta.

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


def main() -> None:
    tabelas = gerar_mer.ler_tabelas(BANCO / "sql" / "api_postgres.sql")
    assert set(tabelas) == set(gerar_mer.LAYOUT_POSTGRES), "tabela nova no PostgreSQL: posicione no submódulo"
    tikz = gerar_mer.gerar_tikz(tabelas, gerar_mer.LAYOUT_POSTGRES, CAMINHOS)
    tikz = tikz.replace("% Gerado por relatorio/gerar_mer.py a partir de sql/: não edite à mão.",
                        "% Gerado por gerar_mer.py (esta pasta) a partir de interface/banco/sql/: não edite à mão.")
    destino = AQUI / "diagramas" / "mer_postgres.tex"
    with open(destino, "w", encoding="utf-8", newline="\n") as arquivo:
        arquivo.write(tikz)
    print(destino.relative_to(AQUI))


if __name__ == "__main__":
    main()
