"""Module D: Information Scoring Module (Step 5: Importance, Redundancy, Info Density, Final Score)."""

from __future__ import annotations

from prompt_compiler.core.domain.models import PromptUnit, RoleCategory
from prompt_compiler.core.domain.policies import ScoringWeights, ThresholdConfig


class InformationScoringModule:
    """Step 5: Information Scoring Module."""

    def __init__(
        self,
        weights: ScoringWeights | None = None,
        thresholds: ThresholdConfig | None = None,
    ) -> None:
        self.weights = weights or ScoringWeights()
        self.thresholds = thresholds or ThresholdConfig()

    def process(self, units: list[PromptUnit]) -> list[PromptUnit]:
        total_tokens_all = sum(len(u.tokens) for u in units) or 1

        for unit in units:
            if unit.is_code:
                unit.importance_score = 1.0
                unit.redundancy_score = 0.0
                unit.density_score = 1.0
                unit.final_score = 1.0
                continue

            # 5.1 Importance Scoring (Role Priority + Entity Bonus)
            priority = self.thresholds.role_priorities.get(unit.role_category, 5)
            entity_bonus = 0.2 if unit.entities else 0.0
            unit.importance_score = min(1.0, (priority / 10.0) + entity_bonus)

            # 5.2 Redundancy Scoring
            unit.redundancy_score = 1.0 if unit.role_category == RoleCategory.REDUNDANT else 0.0

            # 5.3 Information Density (Important Tokens / Total Tokens)
            unit_tokens_len = len(unit.tokens) or 1
            num_important = len(
                [t for t, pos in unit.pos_tags if pos in {"NOUN", "VERB", "ADJ", "NEG"}]
            )
            unit.density_score = min(1.0, num_important / unit_tokens_len)

            # 5.4 Final Score Calculation
            final = (
                (self.weights.importance_weight * unit.importance_score)
                + (self.weights.density_weight * unit.density_score)
                - (self.weights.redundancy_penalty * unit.redundancy_score)
            )
            unit.final_score = max(0.0, min(1.0, final))

        return units
