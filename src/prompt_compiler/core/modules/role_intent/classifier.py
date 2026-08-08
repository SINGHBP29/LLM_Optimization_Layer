"""Module C: Semantic & Role Identification Module (Step 4)."""

from __future__ import annotations

import re

from prompt_compiler.core.domain.models import PromptUnit, RoleCategory
from prompt_compiler.infrastructure.config_store.role_confidence_config import RoleConfidenceConfig

_GREETINGS = re.compile(r"^(hi|hello|hey|greetings|good morning|good evening)\b", re.IGNORECASE)
_FILLER_POLITENESS = re.compile(
    r"^(could you please|can you please|please|would you mind|kindly)\b", re.IGNORECASE
)
_NEGATIONS = re.compile(r"\b(don't|do not|avoid|never|no|without|don't)\b", re.IGNORECASE)
_CONSTRAINTS = re.compile(
    r"\b(keep it simple|simple terms|only|must|exactly|restricted to)\b", re.IGNORECASE
)
_CONTEXT = re.compile(
    r"\b(i am a beginner|i am a junior|for my project|in detail|experience level)\b", re.IGNORECASE
)
_OUTPUT_FORMAT = re.compile(
    r"\b(python example|give in table|bullet points|format|code example)\b", re.IGNORECASE
)
_TASK_INTENT = re.compile(
    r"\b(explain|explaining|build|building|create|creating|write|writing|implement|implementing|fix|fixing|refactor|refactoring|show|showing|audit|auditing|convert|converting|query|querying)\b",
    re.IGNORECASE,
)


class RoleIntentModule:
    """Step 4: Semantic & Role Identification Module.

    Args:
        conf: Optional :class:`RoleConfidenceConfig` instance to override
              the default confidence weights.  Pass a custom config to tune
              classifier behaviour without touching source code::

                  from prompt_compiler.infrastructure.config_store import RoleConfidenceConfig
                  from prompt_compiler.core.modules.role_intent.classifier import RoleIntentModule

                  module = RoleIntentModule(conf=RoleConfidenceConfig(matched_role_confidence=0.85))
    """

    def __init__(self, conf: RoleConfidenceConfig | None = None) -> None:
        self._conf = conf if conf is not None else RoleConfidenceConfig()

    def process(self, units: list[PromptUnit]) -> list[PromptUnit]:
        seen_texts: set[str] = set()

        for unit in units:
            if unit.is_code:
                unit.role_category = RoleCategory.TASK_INTENT
                unit.role_confidence = self._conf.code_block_confidence
                continue

            text_clean = unit.text.strip().casefold()

            # Redundancy check
            if text_clean in seen_texts:
                unit.role_category = RoleCategory.REDUNDANT
                unit.role_confidence = self._conf.redundant_confidence
                continue
            seen_texts.add(text_clean)

            # Prioritize actionable task roles over polite prefixes
            if _TASK_INTENT.search(unit.text):
                unit.role_category = RoleCategory.TASK_INTENT
            elif _NEGATIONS.search(unit.text):
                unit.role_category = RoleCategory.NEGATION
            elif _OUTPUT_FORMAT.search(unit.text):
                unit.role_category = RoleCategory.OUTPUT_FORMAT
            elif _CONSTRAINTS.search(unit.text):
                unit.role_category = RoleCategory.CONSTRAINT
            elif _CONTEXT.search(unit.text):
                unit.role_category = RoleCategory.CONTEXT
            elif _FILLER_POLITENESS.search(unit.text):
                unit.role_category = RoleCategory.FILLER_POLITENESS
            elif _GREETINGS.search(unit.text):
                unit.role_category = RoleCategory.GREETING
            else:
                unit.role_category = RoleCategory.UNCLASSIFIED

            unit.role_confidence = self._conf.matched_role_confidence

        return units
