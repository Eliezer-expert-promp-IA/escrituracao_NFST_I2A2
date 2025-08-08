from __future__ import annotations

from pathlib import Path
from typing import Any

from openpyxl import Workbook


def export_to_excel(records: list[dict[str, Any]], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "nfst_escrituracao.xlsx"

    wb = Workbook()
    ws = wb.active
    ws.title = "NFST"

    # Cabeçalhos a partir das chaves do primeiro registro
    headers: list[str] = []
    if records:
        headers = list(records[0].keys())
        ws.append(headers)
        for rec in records:
            ws.append([rec.get(h) for h in headers])
    else:
        ws.append(["sem_registros"])  # garante planilha válida

    wb.save(output_path)
    return output_path