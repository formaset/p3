"""Адаптивный контроллер, выдающий рекомендации по управлению."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from monitoring.core.config import Thresholds
from monitoring.processing.predictor import Forecast


@dataclass
class ControlAction:
    metric: str
    level: str
    description: str


class AdaptiveController:
    """Преобразует прогнозы в управляющие воздействия."""

    def __init__(self, thresholds: Thresholds) -> None:
        self._thresholds = thresholds

    def calculate(self, forecasts: Dict[str, Forecast]) -> List[ControlAction]:
        actions: List[ControlAction] = []
        for metric, forecast in forecasts.items():
            limit = self._thresholds.limits.get(metric)
            if limit is None:
                continue
            ratio = forecast.prediction / limit
            if ratio >= 1.2:
                level = "авария"
                description = "Немедленная остановка оборудования и уведомление персонала"
            elif ratio >= 1.0:
                level = "опасно"
                description = "Снижение мощности и усиленный мониторинг"
            elif ratio >= 0.8:
                level = "предупреждение"
                description = "Настройка режимов работы для стабилизации"
            else:
                level = "норма"
                description = "Работа в штатном режиме"
            actions.append(
                ControlAction(
                    metric=metric,
                    level=level,
                    description=description,
                )
            )
        return actions
