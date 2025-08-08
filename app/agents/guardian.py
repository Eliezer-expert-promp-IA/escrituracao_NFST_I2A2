from __future__ import annotations

import logging
from pathlib import Path
from typing import Iterable


logger = logging.getLogger(__name__)


ALLOWED_UPLOAD_SUFFIXES = {".pdf", ".png", ".jpg", ".jpeg", ".zip"}


class GuardianAgent:
    def validate_text_input(self, text: str) -> tuple[bool, str | None]:
        if not text:
            return False, "Texto vazio."
        lowered = text.lower()
        forbidden_markers = ["drop table", "--", ";--", "</script>", "curl ", "rm -rf /"]
        if any(marker in lowered for marker in forbidden_markers):
            return False, "Entrada contém padrões potencialmente maliciosos."
        return True, None

    def validate_files(self, files: Iterable[Path]) -> tuple[bool, str | None]:
        for file_path in files:
            suffix = file_path.suffix.lower()
            if suffix not in ALLOWED_UPLOAD_SUFFIXES:
                return False, f"Extensão de arquivo não permitida: {suffix}"
            if file_path.stat().st_size == 0:
                return False, f"Arquivo vazio: {file_path.name}"
        return True, None