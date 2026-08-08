"""Observability & Monitoring: Dashboards (Grafana)."""

from __future__ import annotations

from typing import Any


class GrafanaDashboardExporter:
    """Exports Grafana dashboard JSON models for monitoring pipeline metrics."""

    def get_dashboard_schema(self) -> dict[str, Any]:
        return {
            "title": "Prompt Optimization Pipeline Dashboard",
            "panels": [
                {"title": "Token Reduction Percentage", "type": "graph"},
                {"title": "Pipeline Step Latency", "type": "histogram"},
                {"title": "Safety Risk Score Triggers", "type": "singlestat"},
            ],
        }
