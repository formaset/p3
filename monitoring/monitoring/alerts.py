"""Обработка событий и уведомлений."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

from monitoring.control.adaptive_controller import ControlAction
from monitoring.core.logger import Logger


@dataclass
class Alert:
    level: str
    message: str


class AlertManager:
    """Консолидирует уведомления от контроллера."""

    def __init__(self, logger: Logger) -> None:
        self._logger = logger
        self._history: List[Alert] = []

    def handle(self, actions: List[ControlAction]) -> None:
        for action in actions:
            message = f"Метрика '{action.metric}' уровень '{action.level}'. {action.description}"
            alert = Alert(level=action.level, message=message)
            self._history.append(alert)
            if action.level in {"опасно", "авария"}:
                self._logger.warning(message)
            else:
                self._logger.info(message)

    @property
    def history(self) -> List[Alert]:
        return list(self._history)
