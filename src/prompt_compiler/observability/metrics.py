"""Observability & Monitoring: Metrics (Prometheus)."""

from __future__ import annotations


class PrometheusMetricsCollector:
    """Prometheus telemetry collector for token optimization metrics."""

    def __init__(self) -> None:
        self.counters: dict[str, int] = {}
        self.histograms: dict[str, list[float]] = {}

    def inc_counter(self, metric_name: str, value: int = 1) -> None:
        self.counters[metric_name] = self.counters.get(metric_name, 0) + value

    def observe_histogram(self, metric_name: str, value: float) -> None:
        if metric_name not in self.histograms:
            self.histograms[metric_name] = []
        self.histograms[metric_name].append(value)
