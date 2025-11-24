"""Текстовая панель мониторинга."""
from __future__ import annotations

from typing import Dict, Iterable

from monitoring.control.adaptive_controller import ControlAction
from monitoring.processing.predictor import Forecast


class ConsoleDashboard:
    """Отрисовывает состояние в консоль."""

    def __init__(self, line_limit: int = 3) -> None:
        self._limit = line_limit

    def show_forecasts(self, forecasts: Dict[str, Forecast]) -> None:
        print("\n[ПРОГНОЗЫ]")
        for metric, forecast in forecasts.items():
            tail = ", ".join(f"{v:.3f}" for v in forecast.history[-self._limit :])
            print(f"- {metric}: прогноз={forecast.prediction:.3f}, история=[{tail}]")

    def show_actions(self, actions: Iterable[ControlAction]) -> None:
        print("[УПРАВЛЕНИЕ]")
        for action in actions:
            print(f"- {action.metric}: {action.level.upper()} — {action.description}")
