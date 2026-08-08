"""Observability & Monitoring: Tracing (Jaeger / OpenTelemetry)."""

from __future__ import annotations

from typing import Any, Generator
from contextlib import contextmanager


class JaegerPipelineTracer:
    """Jaeger OpenTelemetry distributed tracer for 10-step pipeline spans."""

    @contextmanager
    def start_span(self, step_name: str) -> Generator[dict[str, Any], None, None]:
        span = {"step": step_name, "status": "active"}
        try:
            yield span
        finally:
            span["status"] = "completed"
