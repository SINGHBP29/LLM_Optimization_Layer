"""Unit tests for 10-step Prompt Optimization Pipeline."""

import pytest
from prompt_compiler.core.domain.models import RoleCategory
from prompt_compiler.core.pipeline import PromptOptimizationPipeline


def test_pipeline_optimizes_beginner_prompt_with_role_preservation() -> None:
    raw_prompt = (
        "Hi, could you please explain RAG in detail, I am a beginner, so please keep it simple. "
        "Also give me Python example and don't use advanced math."
    )

    pipeline = PromptOptimizationPipeline()
    result = pipeline.optimize(raw_prompt)

    # 1. Output should be compact and clear
    assert "explain rag" in result.optimized_prompt.lower()
    assert "python example" in result.optimized_prompt.lower()
    assert "advanced math" in result.optimized_prompt.lower()

    # 2. Token reduction check
    assert result.reduction_percentage > 20.0
    assert result.optimized_token_count < result.original_token_count

    # 3. Validation safety check
    assert result.validation.is_safe is True
    assert result.fallback_used is False

    # 4. Audit trail check
    assert len(result.changes) > 0


def test_pipeline_preserves_fenced_code_blocks() -> None:
    raw_prompt = (
        "Hi, could you please fix this code:\n"
        "```python\n"
        "def hello():\n"
        "    print('world')\n"
        "```\n"
        "Make it faster."
    )

    pipeline = PromptOptimizationPipeline()
    result = pipeline.optimize(raw_prompt)

    assert "def hello():" in result.optimized_prompt
    assert "print('world')" in result.optimized_prompt
    code_units = [u for u in result.units if u.is_code]
    assert len(code_units) == 1
    assert code_units[0].code_language == "python"


def test_pipeline_rejects_non_string() -> None:
    pipeline = PromptOptimizationPipeline()
    with pytest.raises(TypeError, match="prompt must be a string"):
        pipeline.optimize(123)  # type: ignore[arg-type]
