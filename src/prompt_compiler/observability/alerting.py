"""Observability & Monitoring: Alerting (Alertmanager)."""

from __future__ import annotations


class AlertmanagerNotifier:
    """Alertmanager integration for notifying on high risk threshold spikes or failures."""

    def trigger_alert(self, alert_name: str, severity: str, message: str) -> dict[str, str]:
        return {
            "alert": alert_name,
            "severity": severity,
            "message": message,
            "status": "firing",
        }
