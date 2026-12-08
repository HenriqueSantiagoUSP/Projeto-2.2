"""
O que a fila guarda: uma leitura de sensor e um alerta, como chegam ao banco local (banco_local.gravar).

No trabalho de Fundamentos, as duas classes ficavam no simulador do controlador (controlador/hub/simulacao.py),
que usa o Faker. A ponte não simula nada, então só as classes vieram para cá, iguais às de lá.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Leitura:
    tipo: str
    lugar: str
    ocorrido_em: datetime
    estado: str | None = None
    valor: float | None = None


@dataclass(frozen=True)
class Alerta:
    id_origem: str
    tipo: str
    estado: str
    inicio: datetime
    fim: datetime | None = None
    id_pulseira: str | None = None
    detalhe: str | None = None
