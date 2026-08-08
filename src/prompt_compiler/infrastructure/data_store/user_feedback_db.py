"""Data Store: User Feedback DB Interface."""

from __future__ import annotations

from typing import Any


class UserFeedbackDBAdapter:
    """User feedback persistence storage."""

    def __init__(self) -> None:
        self._feedback: list[dict[str, Any]] = []

    def save_feedback(self, prompt_id: str, score: int, comment: str) -> None:
        self._feedback.append({"prompt_id": prompt_id, "score": score, "comment": comment})
