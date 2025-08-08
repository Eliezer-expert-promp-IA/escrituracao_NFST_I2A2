from __future__ import annotations

from pathlib import Path
from typing import Any

from .ingestion import ingest_files
from .extraction import extract_structured_data
from .transform import transform_records_to_dominium_json
from .export import export_to_excel


class NFSTPipeline:
    def run(self, uploaded_paths: list[Path], output_dir: Path) -> tuple[list[dict[str, Any]], Path]:
        files = ingest_files(uploaded_paths)
        extracted = extract_structured_data(files)
        json_records = transform_records_to_dominium_json(extracted)
        excel_path = export_to_excel(json_records, output_dir)
        return json_records, excel_path