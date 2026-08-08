"""Response Management: User Feedback Collector."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class UserFeedback:
    prompt_id: str
    rating: int  # 1 to 5
    comments: str | None = None
    was_helpful: bool = True


class UserFeedbackCollector:
    """Collects and stores user feedback on optimized prompt outputs."""

    def __init__(self) -> None:
        self._feedback_store: list[UserFeedback] = []

    def record(self, feedback: UserFeedback) -> None:
        self._feedback_store.append(feedback)

    def get_all(self) -> list[UserFeedback]:
        return list(self._feedback_store)
