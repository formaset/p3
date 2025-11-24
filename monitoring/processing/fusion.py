"""Агрегация и слияние данных из нескольких источников."""
from __future__ import annotations

from collections import defaultdict
from typing import Dict, List

from monitoring.data.base import Measurement


class FusionEngine:
    """Объединяет измерения по метрикам и источникам."""

    def __init__(self, source_weights: Dict[str, float]) -> None:
        self._weights = source_weights

    def merge(self, measurements: Dict[str, Measurement]) -> Dict[str, float]:
        values: Dict[str, List[float]] = defaultdict(list)
        weights: Dict[str, List[float]] = defaultdict(list)

        for _, measurement in measurements.items():
            values[measurement.metric].append(measurement.value)
            weights[measurement.metric].append(self._weights.get(measurement.source, 1.0))

        aggregated: Dict[str, float] = {}
        for metric, metric_values in values.items():
            metric_weights = weights[metric]
            if not metric_values:
                continue
            weighted_sum = sum(v * w for v, w in zip(metric_values, metric_weights))
            normalizer = sum(metric_weights) or 1
            aggregated[metric] = weighted_sum / normalizer
        return aggregated
