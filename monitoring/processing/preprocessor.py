"""Предобработка измерений перед агрегацией."""
from __future__ import annotations

from typing import Dict

from monitoring.data.base import Measurement


class Preprocessor:
    """Выполняет фильтрацию, нормализацию и заполнение пропусков."""

    def __init__(self, metric_limits: Dict[str, float]) -> None:
        self._limits = metric_limits

    def process(self, measurements: Dict[str, Measurement]) -> Dict[str, Measurement]:
        cleaned: Dict[str, Measurement] = {}
        for key, measurement in measurements.items():
            if not self._is_valid(measurement):
                continue
            normalized = self._normalize(measurement)
            cleaned[key] = normalized
        return cleaned

    def _is_valid(self, measurement: Measurement) -> bool:
        limit = self._limits.get(measurement.metric)
        if limit is None:
            return False
        return measurement.value >= 0 and measurement.value <= limit * 5

    def _normalize(self, measurement: Measurement) -> Measurement:
        limit = self._limits[measurement.metric]
        normalized_value = min(measurement.value / limit, 1.5)
        return Measurement(
            source=measurement.source,
            metric=measurement.metric,
            value=normalized_value,
            timestamp=measurement.timestamp,
        )
