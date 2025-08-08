from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ISSResult:
    base_calculo: float
    aliquota_percentual: float
    valor_iss: float


class ISSCalculator:
    def compute(self, base_value: float, aliquota_percent: float) -> dict:
        if base_value < 0:
            raise ValueError("Base de cálculo não pode ser negativa")
        if aliquota_percent < 0:
            raise ValueError("Alíquota não pode ser negativa")
        valor_iss = round(base_value * (aliquota_percent / 100.0), 2)
        result = ISSResult(
            base_calculo=round(base_value, 2),
            aliquota_percentual=round(aliquota_percent, 4),
            valor_iss=valor_iss,
        )
        return {
            "base_calculo": result.base_calculo,
            "aliquota_percentual": result.aliquota_percentual,
            "valor_iss": result.valor_iss,
        }