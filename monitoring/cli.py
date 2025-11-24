"""Точка входа в систему интеллектуального мониторинга."""
from __future__ import annotations

import time
from typing import Dict, List

from monitoring.control.adaptive_controller import AdaptiveController
from monitoring.core.config import Config
from monitoring.core.logger import Logger
from monitoring.data.external_api import ExternalAPISource
from monitoring.data.sensors import Sensor, SensorSource
from monitoring.monitoring.alerts import AlertManager
from monitoring.monitoring.dashboard import ConsoleDashboard
from monitoring.processing.fusion import FusionEngine
from monitoring.processing.predictor import Forecast, ForecastModel
from monitoring.processing.preprocessor import Preprocessor
from monitoring.storage.repository import MeasurementRepository


class Application:
    """Объединяет все подсистемы в единый конвейер."""

    def __init__(self, config: Config, logger: Logger | None = None) -> None:
        self.config = config
        self.logger = logger or Logger()
        self.repository = MeasurementRepository()
        self.preprocessor = Preprocessor(metric_limits=config.target_thresholds.limits)
        self.fusion_engine = FusionEngine(source_weights=config.base_weights)
        self.model = ForecastModel(window=config.smoothing_window)
        self.controller = AdaptiveController(config.target_thresholds)
        self.dashboard = ConsoleDashboard()
        self.alerts = AlertManager(self.logger)
        self.sources = self._build_sources()

    def _build_sources(self) -> List[SensorSource | ExternalAPISource]:
        sensors: List[Sensor] = []
        for i in range(self.config.sensor_count):
            sensors.append(
                Sensor(
                    identifier=f"Sensor-{i+1}",
                    metrics=self.config.metrics,
                    noise=0.08 if i % 2 == 0 else 0.03,
                )
            )
        return [SensorSource(sensors), ExternalAPISource()]

    def _load(self) -> Dict[str, float]:
        aggregated_values: Dict[str, float] = {}
        for source in self.sources:
            measurements = source.fetch()
            self.repository.bulk_save(measurements)
            cleaned = self.preprocessor.process(measurements)
            fused = self.fusion_engine.merge(cleaned)
            aggregated_values.update(fused)
        return aggregated_values

    def _run_cycle(self) -> None:
        aggregated = self._load()
        forecasts = self.model.update(aggregated)
        actions = self.controller.calculate(forecasts)
        self.alerts.handle(actions)
        self._show(forecasts, actions)

    def _show(self, forecasts: Dict[str, Forecast], actions) -> None:
        self.dashboard.show_forecasts(forecasts)
        self.dashboard.show_actions(actions)

    def run(self, cycles: int = 5) -> None:
        self.logger.info("Запуск системы мониторинга")
        for iteration in range(cycles):
            self.logger.info(f"Цикл {iteration + 1}/{cycles}")
            self._run_cycle()
            time.sleep(self.config.cycle_pause)
        self.logger.info("Работа завершена")


def main() -> None:
    config = Config()
    app = Application(config=config)
    app.run(cycles=3)


if __name__ == "__main__":
    main()
