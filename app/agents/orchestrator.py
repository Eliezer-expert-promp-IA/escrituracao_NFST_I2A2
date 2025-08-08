from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.agents.guardian import GuardianAgent
from app.modules.nfst.pipeline import NFSTPipeline
from app.modules.iss.calculation import ISSCalculator


logger = logging.getLogger(__name__)


@dataclass
class OrchestratorResponse:
    success: bool
    message: str
    payload: dict[str, Any] | None = None


class OrchestratorAgent:
    def __init__(self) -> None:
        self.guardian = GuardianAgent()
        self.nfst_pipeline = NFSTPipeline()
        self.iss_calculator = ISSCalculator()

    def handle_nfst(self, uploaded_paths: list[Path], output_dir: Path) -> OrchestratorResponse:
        ok, reason = self.guardian.validate_files(uploaded_paths)
        if not ok:
            return OrchestratorResponse(False, reason or "Falha na validação dos arquivos")
        try:
            json_records, excel_path = self.nfst_pipeline.run(uploaded_paths, output_dir)
            return OrchestratorResponse(True, "Processamento concluído", {
                "records": json_records,
                "excel_path": str(excel_path),
            })
        except Exception as exc:  # noqa: BLE001
            logger.exception("Erro no fluxo NFST")
            return OrchestratorResponse(False, f"Erro no fluxo NFST: {exc}")

    def handle_iss(self, base_service_value: float, aliquota_percent: float) -> OrchestratorResponse:
        try:
            result = self.iss_calculator.compute(base_service_value, aliquota_percent)
            return OrchestratorResponse(True, "Cálculo realizado", result)
        except Exception as exc:  # noqa: BLE001
            logger.exception("Erro no fluxo ISS")
            return OrchestratorResponse(False, f"Erro no fluxo ISS: {exc}")