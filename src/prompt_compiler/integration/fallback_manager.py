"""Integration Layer: Fallback Manager."""

from __future__ import annotations

from typing import Any, Callable


class FallbackManager:
    """Manages primary LLM provider execution with fallback cascade."""

    def __init__(self, primary: str = "openai", fallbacks: list[str] | None = None) -> None:
        self.primary = primary
        self.fallbacks = fallbacks or ["anthropic", "gemini"]

    def execute_with_fallback(
        self,
        call_fn: Callable[[str], dict[str, Any]],
        prompt: str,
    ) -> dict[str, Any]:
        providers = [self.primary] + self.fallbacks
        errors = []

        for provider in providers:
            try:
                result = call_fn(provider)
                result["executed_provider"] = provider
                return result
            except Exception as exc:
                errors.append(f"{provider}: {exc}")

        return {
            "status": "error",
            "errors": errors,
            "prompt": prompt,
        }
