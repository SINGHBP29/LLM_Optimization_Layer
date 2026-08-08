"""Inbound port for the prompt-cleaning use case."""

from __future__ import annotations

from typing import Protocol

from .domain import CleaningPolicy, CleaningResult


class PromptCleaner(Protocol):
    """Cleans a prompt without generating or inferring new meaning."""

    def clean(self, prompt: str, policy: CleaningPolicy | None = None) -> CleaningResult: ...
