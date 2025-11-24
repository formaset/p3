"""Простейший логгер для визуализации работы подсистем."""
from __future__ import annotations

import datetime
from typing import Iterable, Protocol


class LogSink(Protocol):
    """Протокол для внешних хранилищ логов."""

    def write(self, message: str) -> None:
        ...


class ConsoleSink:
    """Пишет логи в стандартный вывод."""

    def write(self, message: str) -> None:
        print(message)


class Logger:
    """Минималистичный логгер с возможностью расширения."""

    def __init__(self, sinks: Iterable[LogSink] | None = None) -> None:
        self._sinks = list(sinks or [ConsoleSink()])

    def _emit(self, message: str) -> None:
        for sink in self._sinks:
            sink.write(message)

    def info(self, text: str) -> None:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._emit(f"[ИНФО {timestamp}] {text}")

    def warning(self, text: str) -> None:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._emit(f"[ПРЕДУПРЕЖДЕНИЕ {timestamp}] {text}")

    def error(self, text: str) -> None:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._emit(f"[ОШИБКА {timestamp}] {text}")
