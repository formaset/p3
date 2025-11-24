"""Симулированные данные от промышленной сети датчиков."""
from __future__ import annotations

import random
import time
from dataclasses import dataclass
from typing import Dict, Iterable, List

from .base import DataSource, Measurement


@dataclass
class Sensor:
    """Описание одного датчика."""

    identifier: str
    metrics: Iterable[str]
    noise: float = 0.05

    def measure(self) -> Dict[str, float]:
        """Сгенерировать измерения с шумом."""
        readings: Dict[str, float] = {}
        for metric in self.metrics:
            baseline = self._baseline(metric)
            noise_offset = random.uniform(-self.noise, self.noise) * baseline
            readings[metric] = baseline + noise_offset
        return readings

    def _baseline(self, metric: str) -> float:
        """Грубые эталонные значения для имитации поведения оборудования."""
        if metric == "температура":
            return random.uniform(60, 85)
        if metric == "давление":
            return random.uniform(6, 12)
        if metric == "вибрация":
            return random.uniform(0.2, 1.0)
        return random.uniform(0.0, 1.0)


class SensorSource(DataSource):
    """Обертка над коллекцией датчиков."""

    def __init__(self, sensors: List[Sensor]) -> None:
        self._sensors = sensors

    def fetch(self) -> Dict[str, Measurement]:
        timestamp = time.time()
        aggregated: Dict[str, Measurement] = {}
        for sensor in self._sensors:
            data = sensor.measure()
            for metric, value in data.items():
                key = f"{sensor.identifier}:{metric}"
                aggregated[key] = Measurement(
                    source="датчики",
                    metric=metric,
                    value=value,
                    timestamp=timestamp,
                )
        return aggregated
