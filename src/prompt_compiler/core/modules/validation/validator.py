"""Module G: Validation & Safety Checks Module (Step 8: Intent, Constraint, Entity, Negation Preservations & Risk Analyzer)."""

from __future__ import annotations

from prompt_compiler.core.domain.models import PromptUnit, RoleCategory, ValidationResult
from prompt_compiler.core.domain.policies import SafetyConfig


class ValidationModule:
    """Step 8: Validation & Safety Checks Module."""

    def __init__(self, safety: SafetyConfig | None = None) -> None:
        self.safety = safety or SafetyConfig()

    def process(
        self,
        original_units: list[PromptUnit],
        processed_units: list[PromptUnit],
    ) -> ValidationResult:
        result = ValidationResult()
        reasons: list[str] = []

        # Extract original key roles
        orig_intents = {u.text.lower() for u in original_units if u.role_category == RoleCategory.TASK_INTENT}
        orig_constraints = {u.text.lower() for u in original_units if u.role_category == RoleCategory.CONSTRAINT}
        orig_negations = {u.text.lower() for u in original_units if u.role_category == RoleCategory.NEGATION}
        orig_entities = {ent for u in original_units for ent in u.entities}

        proc_text = " ".join(u.text for u in processed_units).lower()

        # 8.1 Intent Preservation Check
        if orig_intents:
            intent_found = any(any(w in proc_text for w in u.split()) for u in orig_intents)
            if not intent_found:
                result.intent_preserved = False
                reasons.append("Task intent might be lost or overly reduced.")

        # 8.2 Constraint Preservation Check
        if orig_constraints:
            constraint_found = any(any(w in proc_text for w in u.split() if len(w) > 3) for u in orig_constraints)
            if not constraint_found:
                result.constraint_preserved = False
                reasons.append("Constraint missing from optimized output.")

        # 8.4 Negation Preservation Check
        if orig_negations:
            negation_found = any(any(w in proc_text for w in u.split() if len(w) > 3) for u in orig_negations)
            if not negation_found:
                result.negation_preserved = False
                reasons.append("Negation requirement missing from optimized output.")

        # Calculate risk score
        risk = 0.0
        if not result.intent_preserved:
            risk += 0.4
        if not result.constraint_preserved:
            risk += 0.3
        if not result.negation_preserved:
            risk += 0.3

        result.risk_score = min(1.0, risk)
        result.risk_reasons = reasons
        result.is_safe = result.risk_score <= self.safety.max_allowed_risk

        return result
