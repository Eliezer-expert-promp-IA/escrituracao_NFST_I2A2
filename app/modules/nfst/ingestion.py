from __future__ import annotations

from pathlib import Path
from typing import Iterable


def ingest_files(input_paths: Iterable[Path]) -> list[Path]:
    files: list[Path] = []
    for path in input_paths:
        if path.is_file():
            files.append(path)
    return files