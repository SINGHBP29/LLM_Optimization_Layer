"""Optimization policies, thresholds, and configuration models."""

from __future__ import annotations

from dataclasses import dataclass, field
from prompt_compiler.core.domain.models import RoleCategory


@dataclass
class ScoringWeights:
    """Weights for Information Scoring (Step 5)."""

    importance_weight: float = 0.5
    density_weight: float = 0.3
    redundancy_penalty: float = 0.2


@dataclass
class ThresholdConfig:
    """Decision Engine score thresholds (Step 6)."""

    keep_threshold: float = 0.6
    compress_threshold: float = 0.35
    role_priorities: dict[RoleCategory, int] = field(
        default_factory=lambda: {
            RoleCategory.TASK_INTENT: 10,
            RoleCategory.CONSTRAINT: 9,
            RoleCategory.NEGATION: 9,
            RoleCategory.OUTPUT_FORMAT: 8,
            RoleCategory.CONTEXT: 6,
            RoleCategory.UNCLASSIFIED: 5,
            RoleCategory.FILLER_POLITENESS: 2,
            RoleCategory.GREETING: 1,
            RoleCategory.REDUNDANT: 0,
        }
    )


@dataclass
class SafetyConfig:
    """Safety and Risk thresholds for Validation (Step 8)."""

    max_allowed_risk: float = 0.3
    require_intent_preservation: bool = True
    require_constraint_preservation: bool = True
    require_negation_preservation: bool = True
    fallback_if_risky: bool = True


@dataclass
class OptimizationPolicy:
    """Complete optimization policy configuration."""

    scoring: ScoringWeights = field(default_factory=ScoringWeights)
    thresholds: ThresholdConfig = field(default_factory=ThresholdConfig)
    safety: SafetyConfig = field(default_factory=SafetyConfig)
    preserve_code_blocks: bool = True
    enable_phrase_compression: bool = True
    enable_template_rewriting: bool = True
