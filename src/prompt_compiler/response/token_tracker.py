"""Response Management: Token Usage & Cost Calculator."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class UsageMetrics:
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    estimated_cost_usd: float


class TokenUsageTracker:
    """Calculates token usage metrics and cost estimates."""

    def calculate(
        self,
        prompt_tokens: int,
        completion_tokens: int,
        cost_per_1k_input: float = 0.0015,
        cost_per_1k_output: float = 0.002,
    ) -> UsageMetrics:
        total = prompt_tokens + completion_tokens
        cost = (prompt_tokens / 1000.0 * cost_per_1k_input) + (
            completion_tokens / 1000.0 * cost_per_1k_output
        )
        return UsageMetrics(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total,
            estimated_cost_usd=round(cost, 6),
        )
