"""
Formato do JSON das respostas (docs/api.md, Convenções).

- instantes em ISO 8601 UTC com Z, sem fração de segundo: "2026-12-03T20:15:00Z" (o Flask, por padrão, usaria o
  formato de data HTTP, "Thu, 03 Dec 2026 20:15:00 GMT");
- datas "AAAA-MM-DD"; UUID como texto;
- acentos legíveis (ensure_ascii = False) e campos na ordem em que a consulta os devolve (sort_keys = False).
"""

from datetime import UTC, date, datetime
from decimal import Decimal
from uuid import UUID

from flask.json.provider import DefaultJSONProvider


def instante_iso(instante: datetime) -> str:
    """datetime com fuso → '2026-12-03T20:15:00Z' (UTC)."""
    return instante.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _serializar(objeto):
    if isinstance(objeto, datetime):       # antes de date: datetime é subclasse de date
        return instante_iso(objeto)
    if isinstance(objeto, date):
        return objeto.isoformat()
    if isinstance(objeto, UUID):
        return str(objeto)
    if isinstance(objeto, Decimal):
        return float(objeto)
    raise TypeError(f"tipo não serializável em JSON: {type(objeto).__name__}")


class ProvedorJSON(DefaultJSONProvider):
    default = staticmethod(_serializar)
    ensure_ascii = False
    sort_keys = False
