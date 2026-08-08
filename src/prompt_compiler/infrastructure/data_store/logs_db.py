"""Data Store: Logs DB Interface (PostgreSQL / MongoDB / File)."""

from __future__ import annotations

from typing import Any


class LogsDBAdapter:
    """Audit logs database adapter."""

    def __init__(self) -> None:
        self._logs: list[dict[str, Any]] = []

    def log_event(self, event_name: str, payload: dict[str, Any]) -> None:
        self._logs.append({"event": event_name, "payload": payload})

    def get_logs(self) -> list[dict[str, Any]]:
        return list(self._logs)
