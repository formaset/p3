"""Простейший предиктор на основе скользящего среднего."""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from typing import Deque, Dict, List


@dataclass
class Forecast:
    metric: str
    prediction: float
    history: List[float] = field(default_factory=list)


class ForecastModel:
    """Сохраняет историю и оценивает тренды."""

    def __init__(self, window: int = 5) -> None:
        self._window = window
        self._buffers: Dict[str, Deque[float]] = {}

    def update(self, aggregated: Dict[str, float]) -> Dict[str, Forecast]:
        forecasts: Dict[str, Forecast] = {}
        for metric, value in aggregated.items():
            buffer = self._buffers.setdefault(metric, deque(maxlen=self._window))
            buffer.append(value)
            prediction = self._predict(buffer)
            forecasts[metric] = Forecast(metric=metric, prediction=prediction, history=list(buffer))
        return forecasts

    def _predict(self, buffer: Deque[float]) -> float:
        if len(buffer) < 2:
            return buffer[-1]
        weights = list(range(1, len(buffer) + 1))
        weighted_sum = sum(v * w for v, w in zip(buffer, weights))
        normalizer = sum(weights)
        return weighted_sum / normalizer
