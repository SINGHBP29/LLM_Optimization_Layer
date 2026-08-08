"""Configuration Store: Role Patterns."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class RolePatternsConfig:
    """Regex patterns for semantic role classification."""

    greetings: list[str] = field(default_factory=lambda: ["hi", "hello", "hey", "greetings"])
    fillers: list[str] = field(
        default_factory=lambda: [
            "could you please",
            "can you please",
            "please",
            "would you mind",
            "kindly",
        ]
    )
    task_verbs: list[str] = field(
        default_factory=lambda: [
            "explain",
            "build",
            "create",
            "write",
            "implement",
            "fix",
            "refactor",
        ]
    )
