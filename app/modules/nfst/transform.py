from __future__ import annotations

from typing import Any


def transform_records_to_dominium_json(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    # Aqui ajustar o schema final exigido pelo ERP alvo (ex: Domínio)
    # Por ora, retornamos um JSON simples compatível com exportação
    return records