"""Backwards compatibility alias for prompt cleaning domain and service."""

from prompt_compiler.core.optimization.cleaning_service import PromptCleaningService
from prompt_compiler.core.optimization.domain import (
    ChangeKind,
    CleaningChange,
    CleaningPolicy,
    CleaningResult,
    CodeBlock,
)

__all__ = [
    "PromptCleaningService",
    "CleaningPolicy",
    "CleaningResult",
    "CleaningChange",
    "ChangeKind",
    "CodeBlock",
]
