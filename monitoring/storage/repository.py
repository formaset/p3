"""Простейшее хранилище для собранных измерений."""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Deque, Dict, Iterable, List

from monitoring.data.base import Measurement


@dataclass
class StorageEntry:
    key: str
    measurement: Measurement


class MeasurementRepository:
    """Хранит последние N измерений для каждой метрики."""

    def __init__(self, depth: int = 1000) -> None:
        self._depth = depth
        self._data: Dict[str, Deque[StorageEntry]] = {}

    def save(self, name: str, measurement: Measurement) -> None:
        queue = self._data.setdefault(name, deque(maxlen=self._depth))
        queue.append(StorageEntry(key=name, measurement=measurement))

    def bulk_save(self, measurements: Dict[str, Measurement]) -> None:
        for name, measurement in measurements.items():
            self.save(name, measurement)

    def get(self, name: str) -> List[Measurement]:
        queue = self._data.get(name, deque())
        return [entry.measurement for entry in queue]

    def tail(self, count: int) -> Iterable[StorageEntry]:
        for queue in self._data.values():
            yield from list(queue)[-count:]
