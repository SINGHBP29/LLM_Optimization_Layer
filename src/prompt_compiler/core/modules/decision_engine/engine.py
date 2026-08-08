"""Module E: Decision Engine (Step 6: Policy Manager, Threshold Manager, Priority Resolver)."""

from __future__ import annotations

from prompt_compiler.core.domain.models import ActionDecision, PromptUnit, RoleCategory
from prompt_compiler.core.domain.policies import ThresholdConfig


class DecisionEngineModule:
    """Step 6: Decision Engine Module."""

    def __init__(self, thresholds: ThresholdConfig | None = None) -> None:
        self.thresholds = thresholds or ThresholdConfig()

    def process(self, units: list[PromptUnit]) -> list[PromptUnit]:
        for unit in units:
            if unit.is_code:
                unit.decision = ActionDecision.KEEP
                unit.decision_reason = "code_block_preserved"
                continue

            # Role-based absolute decisions
            if unit.role_category in {RoleCategory.GREETING, RoleCategory.REDUNDANT}:
                unit.decision = ActionDecision.REMOVE
                unit.decision_reason = f"role_{unit.role_category.value.lower()}_removed"
            elif unit.role_category == RoleCategory.FILLER_POLITENESS:
                unit.decision = ActionDecision.REMOVE
                unit.decision_reason = "politeness_filler_removed"
            elif unit.role_category in {RoleCategory.TASK_INTENT, RoleCategory.CONSTRAINT, RoleCategory.NEGATION}:
                unit.decision = ActionDecision.KEEP
                unit.decision_reason = f"essential_role_{unit.role_category.value.lower()}"
            elif unit.final_score >= self.thresholds.keep_threshold:
                unit.decision = ActionDecision.KEEP
                unit.decision_reason = "high_score_keep"
            elif unit.final_score >= self.thresholds.compress_threshold:
                unit.decision = ActionDecision.COMPRESS
                unit.decision_reason = "medium_score_compress"
            else:
                unit.decision = ActionDecision.REMOVE
                unit.decision_reason = "low_score_remove"

        return units
