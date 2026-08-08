"""Data Store: Analytics DB Interface."""

from __future__ import annotations

from typing import Any


class AnalyticsDBAdapter:
    """Token savings and optimization performance analytics database."""

    def __init__(self) -> None:
        self._records: list[dict[str, Any]] = []

    def record_metrics(
        self,
        original_tokens: int,
        optimized_tokens: int,
        reduction_percentage: float,
    ) -> None:
        self._records.append(
            {
                "original_tokens": original_tokens,
                "optimized_tokens": optimized_tokens,
                "reduction_percentage": reduction_percentage,
            }
        )
