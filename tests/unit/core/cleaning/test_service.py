from prompt_compiler.core.cleaning import CleaningPolicy, PromptCleaningService
from prompt_compiler.core.cleaning.domain import ChangeKind


def test_default_policy_only_normalizes_prose_whitespace() -> None:
    result = PromptCleaningService().clean("Please   fix  auth.\n\n\nFix auth.  Fix auth.")

    assert result.cleaned == "Please fix auth.\n\nFix auth. Fix auth."
    assert [change.kind for change in result.changes] == [ChangeKind.WHITESPACE_NORMALIZED]


def test_semantic_risk_reductions_require_explicit_opt_in() -> None:
    policy = CleaningPolicy(remove_duplicate_sentences=True, remove_safe_filler_prefixes=True)
    result = PromptCleaningService().clean("Please fix auth. Fix auth. Fix auth.", policy)

    assert result.cleaned == "fix auth."
    assert ChangeKind.FILLER_PREFIX_REMOVED in {change.kind for change in result.changes}
    assert ChangeKind.DUPLICATE_SENTENCE_REMOVED in {change.kind for change in result.changes}


def test_preserves_fenced_code_byte_for_byte_and_detects_language() -> None:
    prompt = "Fix this:\r\n```python\r\ndef f():\r\n    return  1\r\n```\r\nPlease explain."
    result = PromptCleaningService().clean(prompt)

    assert result.cleaned == prompt
    assert result.code_blocks[0].language == "python"
    assert result.code_blocks[0].content == "def f():\r\n    return  1"


def test_default_does_not_reduce_intentional_repetition() -> None:
    result = PromptCleaningService().clean("Do not delete this. Do not delete this.")

    assert result.cleaned == "Do not delete this. Do not delete this."


def test_urls_and_versions_are_not_modified_by_default() -> None:
    prompt = "Upgrade https://example.com/api/v1.2 to version 1.2.3."
    assert PromptCleaningService().clean(prompt).cleaned == prompt


def test_rejects_non_string_input() -> None:
    try:
        PromptCleaningService().clean(42)  # type: ignore[arg-type]
    except TypeError as error:
        assert str(error) == "prompt must be a string"
    else:
        raise AssertionError("Expected TypeError")
