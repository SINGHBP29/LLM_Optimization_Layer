"""Provider-agnostic estimates; not a substitute for provider billing."""

from __future__ import annotations

import re
from dataclasses import dataclass

_LEXEME_PATTERN = re.compile(r"\w+|[^\w\s]", re.UNICODE)
ESTIMATION_METHOD = "regex_lexeme_count_v1"


@dataclass(frozen=True, slots=True)
class PromptCostEstimate:
    """Token and input-cost estimate generated without an LLM or provider SDK."""

    original_tokens: int
    compiled_tokens: int
    saved_tokens: int
    estimated_input_cost: float
    estimated_saved_cost: float
    input_cost_per_million_tokens: float
    estimation_method: str = ESTIMATION_METHOD


def estimate_tokens(text: str) -> int:
    """Return a stable lexical-token proxy, not a provider tokenizer result."""
    return len(_LEXEME_PATTERN.findall(text))


def estimate_prompt_cost(
    original: str, compiled: str, input_cost_per_million_tokens: float = 0.0
) -> PromptCostEstimate:
    """Estimate input cost using a user-provided price per million tokens."""
    if input_cost_per_million_tokens < 0:
        raise ValueError("input_cost_per_million_tokens must be non-negative")

    original_tokens = estimate_tokens(original)
    compiled_tokens = estimate_tokens(compiled)
    saved_tokens = original_tokens - compiled_tokens
    unit_cost = input_cost_per_million_tokens / 1_000_000
    return PromptCostEstimate(
        original_tokens=original_tokens,
        compiled_tokens=compiled_tokens,
        saved_tokens=saved_tokens,
        estimated_input_cost=original_tokens * unit_cost,
        estimated_saved_cost=saved_tokens * unit_cost,
        input_cost_per_million_tokens=input_cost_per_million_tokens,
    )
