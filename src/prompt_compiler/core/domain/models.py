"""Core domain models for the Prompt Optimization Pipeline."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Any


class RoleCategory(str, Enum):
    """Semantic role categories identified in Step 4."""

    GREETING = "GREETING"
    FILLER_POLITENESS = "FILLER_POLITENESS"
    TASK_INTENT = "TASK_INTENT"
    CONSTRAINT = "CONSTRAINT"
    NEGATION = "NEGATION"
    CONTEXT = "CONTEXT"
    OUTPUT_FORMAT = "OUTPUT_FORMAT"
    REDUNDANT = "REDUNDANT"
    UNCLASSIFIED = "UNCLASSIFIED"


class ActionDecision(str, Enum):
    """Actions decided by Decision Engine (Step 6)."""

    KEEP = "KEEP"
    COMPRESS = "COMPRESS"
    REMOVE = "REMOVE"


@dataclass(frozen=True)
class AuditChange:
    """Audit entry documenting every prompt modification."""

    step: str
    kind: str
    original_snippet: str
    modified_snippet: str
    reason: str


@dataclass
class PromptUnit:
    """Represents a discrete text unit (sentence or chunk) through the pipeline."""

    id: int
    text: str
    raw_text: str
    is_code: bool = False
    code_language: str | None = None
    start_idx: int = 0
    end_idx: int = 0
    tokens: list[str] = field(default_factory=list)
    pos_tags: list[tuple[str, str]] = field(default_factory=list)
    dependency_tree: list[dict[str, Any]] = field(default_factory=list)
    entities: list[tuple[str, str]] = field(default_factory=list)
    role_category: RoleCategory = RoleCategory.UNCLASSIFIED
    role_confidence: float = 1.0
    importance_score: float = 0.0
    redundancy_score: float = 0.0
    density_score: float = 0.0
    final_score: float = 0.0
    decision: ActionDecision = ActionDecision.KEEP
    decision_reason: str = "default_keep"


@dataclass
class ValidationResult:
    """Safety and preservation check outcomes from Step 8."""

    is_safe: bool = True
    intent_preserved: bool = True
    constraint_preserved: bool = True
    entity_preserved: bool = True
    negation_preserved: bool = True
    risk_score: float = 0.0
    risk_reasons: list[str] = field(default_factory=list)


@dataclass
class OptimizationResult:
    """Final optimized prompt output package from Step 9."""

    original_prompt: str
    optimized_prompt: str
    units: list[PromptUnit]
    changes: list[AuditChange]
    validation: ValidationResult
    original_token_count: int
    optimized_token_count: int
    reduction_percentage: float
    fallback_used: bool = False
