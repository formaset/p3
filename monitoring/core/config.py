"""Конфигурация системы мониторинга и интеграции данных."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class Thresholds:
    """Граничные значения для принятия решений контроллера."""

    limits: Dict[str, float] = field(
        default_factory=lambda: {"температура": 80.0, "давление": 10.0, "вибрация": 0.8}
    )


@dataclass
class Config:
    """Базовая конфигурация приложения."""

    sensor_count: int = 6
    smoothing_window: int = 5
    cycle_pause: float = 0.5
    base_weights: Dict[str, float] = field(default_factory=lambda: {"датчики": 0.6, "api": 0.4})
    target_thresholds: Thresholds = field(default_factory=Thresholds)
    metrics: List[str] = field(default_factory=lambda: ["температура", "давление", "вибрация"])

    def copy(self) -> "Config":
        """Создать копию конфигурации для защищенных сценариев."""
        return Config(
            sensor_count=self.sensor_count,
            smoothing_window=self.smoothing_window,
            cycle_pause=self.cycle_pause,
            base_weights=dict(self.base_weights),
            target_thresholds=Thresholds(limits=dict(self.target_thresholds.limits)),
            metrics=list(self.metrics),
        )
