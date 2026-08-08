"""Infrastructure: Configuration Store."""

from __future__ import annotations

from typing import Any


class ConfigStore:
    """Manages system, rules, threshold, and role pattern configurations."""

    def __init__(self) -> None:
        self._store: dict[str, Any] = {
            "system": {"environment": "production", "max_input_length": 50000},
            "rules": {"preserve_code": True, "strict_negations": True},
            "thresholds": {"keep": 0.6, "compress": 0.35, "safety_risk_max": 0.3},
            "role_patterns": {
                "greetings": ["hi", "hello", "hey"],
                "fillers": ["could you please", "can you please", "please"],
            },
            # Role confidence weights — override these to tune classifier behaviour.
            # See RoleConfidenceConfig for field descriptions.
            "role_confidence": {
                "code_block_confidence": 1.0,
                "redundant_confidence": 0.95,
                "matched_role_confidence": 0.9,
                "ml_stub_confidence": 0.95,
            },
        }

    def get(self, category: str) -> dict[str, Any]:
        return self._store.get(category, {})

    def update(self, category: str, updates: dict[str, Any]) -> None:
        if category not in self._store:
            self._store[category] = {}
        self._store[category].update(updates)

