"""Domain types for lossless prompt cleaning."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class ChangeKind(StrEnum):
    WHITESPACE_NORMALIZED = "whitespace_normalized"
    DUPLICATE_SENTENCE_REMOVED = "duplicate_sentence_removed"
    FILLER_PREFIX_REMOVED = "filler_prefix_removed"


@dataclass(frozen=True, slots=True)
class CleaningPolicy:
    """Explicit controls for the conservative cleaning pass.

    The default policy is semantics-preserving: it only normalizes prose
    whitespace. Reductions that can change emphasis or tone require opt-in.
    """

    remove_duplicate_sentences: bool = False
    remove_safe_filler_prefixes: bool = False


@dataclass(frozen=True, slots=True)
class CodeBlock:
    """A fenced code block observed in the original prompt."""

    language: str | None
    content: str


@dataclass(frozen=True, slots=True)
class CleaningChange:
    kind: ChangeKind
    detail: str


@dataclass(frozen=True, slots=True)
class CleaningResult:
    """Output and audit data from a deterministic cleaning operation."""

    original: str
    cleaned: str
    code_blocks: tuple[CodeBlock, ...]
    changes: tuple[CleaningChange, ...] = field(default_factory=tuple)

    @property
    def changed(self) -> bool:
        return self.original != self.cleaned
