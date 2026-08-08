"""Configuration Store: System Config."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class SystemConfig:
    """System runtime configurations."""

    environment: str = "production"
    max_input_length_chars: int = 50000
    timeout_ms: int = 2000
    enable_cache: bool = True
