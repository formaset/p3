"""Базовые классы для источников данных."""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict


@dataclass
class Measurement:
    """Единичное измерение технологического процесса."""

    source: str
    metric: str
    value: float
    timestamp: float


class DataSource(ABC):
    """Абстрактный источник данных."""

    @abstractmethod
    def fetch(self) -> Dict[str, Measurement]:
        """Вернуть словарь метрика -> измерение."""
        raise NotImplementedError
