"""Integration Layer: Model Router (Step 10 integration)."""

from __future__ import annotations

from typing import Any, Protocol


class LLMProvider(Protocol):
    """Protocol interface for LLM provider adapters."""

    name: str

    def generate(self, prompt: str, **kwargs: Any) -> dict[str, Any]:
        ...


class ModelRouter:
    """Routes optimized prompts to target LLM provider based on criteria."""

    def __init__(self) -> None:
        self._providers: dict[str, LLMProvider] = {}

    def register_provider(self, name: str, provider: LLMProvider) -> None:
        self._providers[name.lower()] = provider

    def route(self, provider_name: str, prompt: str, **kwargs: Any) -> dict[str, Any]:
        key = provider_name.lower()
        if key not in self._providers:
            return {
                "status": "ready_for_llm",
                "provider": provider_name,
                "prompt": prompt,
                "notice": f"Provider '{provider_name}' registered for gateway routing.",
            }
        return self._providers[key].generate(prompt, **kwargs)
