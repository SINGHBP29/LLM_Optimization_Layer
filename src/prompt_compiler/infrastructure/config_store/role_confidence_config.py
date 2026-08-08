"""Configuration Store: Role Confidence Weights.

This module exposes all confidence/weight values used by the
RoleIntentModule classifier and the ML model stub as a single,
user-facing configuration object.

Users can override any weight at instantiation time:

    from prompt_compiler.infrastructure.config_store import RoleConfidenceConfig
    from prompt_compiler.core.modules.role_intent import RoleIntentModule

    conf = RoleConfidenceConfig(matched_role_confidence=0.85)
    module = RoleIntentModule(conf=conf)
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RoleConfidenceConfig:
    """Confidence weights for the semantic role classification step.

    Attributes:
        code_block_confidence: Assigned to fenced code blocks (always
            classified as TASK_INTENT). Should be 1.0 in most cases.
        redundant_confidence: Assigned to sentences detected as exact
            duplicates of an earlier unit.
        matched_role_confidence: Assigned to every sentence that matched
            one of the regex-based role patterns (TASK_INTENT, NEGATION,
            OUTPUT_FORMAT, CONSTRAINT, CONTEXT, FILLER_POLITENESS,
            GREETING).
        ml_stub_confidence: Fallback confidence returned by the ML model
            stub until a real trained model is loaded via ModelStore.
    """

    code_block_confidence: float = 1.0
    redundant_confidence: float = 0.95
    matched_role_confidence: float = 0.9
    ml_stub_confidence: float = 0.95
