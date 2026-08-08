import pytest

from prompt_compiler.core.metrics import estimate_prompt_cost, estimate_tokens


def test_estimates_lexical_tokens_and_input_cost() -> None:
    estimate = estimate_prompt_cost("Fix  bug!", "Fix bug!", 2.5)

    assert estimate_tokens("Fix bug!") == 3
    assert estimate.original_tokens == 3
    assert estimate.compiled_tokens == 3
    assert estimate.saved_tokens == 0
    assert estimate.estimated_input_cost == pytest.approx(0.0000075)


def test_rejects_negative_input_price() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        estimate_prompt_cost("a", "a", -1)
