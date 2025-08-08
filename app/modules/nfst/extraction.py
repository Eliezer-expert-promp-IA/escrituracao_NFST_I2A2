from __future__ import annotations

from pathlib import Path
from typing import Any


# Stub: em produção, integrar com LLM + OCR conforme README

def extract_structured_data(files: list[Path]) -> list[dict[str, Any]]:
    extracted: list[dict[str, Any]] = []
    for f in files:
        extracted.append({
            "arquivo": f.name,
            "cnpj_prestador": "00.000.000/0000-00",
            "cnpj_tomador": "11.111.111/1111-11",
            "valor_servico": 100.0,
            "municipio": "Sao Paulo",
        })
    return extracted