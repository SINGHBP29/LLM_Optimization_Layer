"""Domain re-exports for backwards compatibility."""

from prompt_compiler.core.optimization.domain import (
    ChangeKind,
    CleaningChange,
    CleaningPolicy,
    CleaningResult,
    CodeBlock,
)

__all__ = [
    "ChangeKind",
    "CleaningChange",
    "CleaningPolicy",
    "CleaningResult",
    "CodeBlock",
]
