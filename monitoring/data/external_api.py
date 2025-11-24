"""Имитация внешнего API, поставляющего агрегированные данные."""
from __future__ import annotations

import random
import time
from typing import Dict

from .base import DataSource, Measurement


class ExternalAPISource(DataSource):
    """Синтетический источник, имитирующий облачный сервис."""

    def __init__(self, name: str = "облако") -> None:
        self.name = name

    def fetch(self) -> Dict[str, Measurement]:
        timestamp = time.time()
        temperature = random.uniform(65, 82)
        pressure = random.uniform(7, 11)
        vibration = random.uniform(0.3, 0.9)
        return {
            "api:температура": Measurement(
                source=self.name,
                metric="температура",
                value=temperature,
                timestamp=timestamp,
            ),
            "api:давление": Measurement(
                source=self.name,
                metric="давление",
                value=pressure,
                timestamp=timestamp,
            ),
            "api:вибрация": Measurement(
                source=self.name,
                metric="вибрация",
                value=vibration,
                timestamp=timestamp,
            ),
        }
