"""Module F: Compression Engine (Step 7: Phrase Compression, Template Rewriting, Redundancy Pruning)."""

from __future__ import annotations

import re
from prompt_compiler.core.domain.models import ActionDecision, AuditChange, PromptUnit

_PREFIX_REDUCTIONS = [
    (re.compile(r"^(hi|hello|hey)(\s+team)?[\s,!]*", re.I), ""),
    (re.compile(r"\bcould you please\b\s*", re.I), ""),
    (re.compile(r"\bcan you please\b\s*", re.I), ""),
    (re.compile(r"\bwould you mind\b\s*", re.I), ""),
    (re.compile(r"\bin detail,?\s*", re.I), ""),
    (re.compile(r"\bso please keep it simple\b", re.I), "in simple terms"),
    (re.compile(r"\balso give me\b", re.I), "Include a"),
    (re.compile(r"\band don't use\b", re.I), "Avoid"),
]


class CompressionEngineModule:
    """Step 7: Compression Engine Module."""

    def process(self, units: list[PromptUnit]) -> tuple[list[PromptUnit], list[AuditChange]]:
        changes: list[AuditChange] = []
        processed_units: list[PromptUnit] = []

        for unit in units:
            if unit.is_code or unit.decision == ActionDecision.REMOVE:
                if unit.decision == ActionDecision.REMOVE:
                    changes.append(
                        AuditChange(
                            step="7.5_remove_redundant",
                            kind="UNIT_REMOVED",
                            original_snippet=unit.raw_text,
                            modified_snippet="",
                            reason=unit.decision_reason,
                        )
                    )
                else:
                    processed_units.append(unit)
                continue

            compressed_text = unit.text

            # Apply 7.2 Template-based Rewriting & Phrase Pruning
            for pattern, repl in _PREFIX_REDUCTIONS:
                if pattern.search(compressed_text):
                    old_txt = compressed_text
                    compressed_text = pattern.sub(repl, compressed_text).strip()
                    if old_txt != compressed_text:
                        changes.append(
                            AuditChange(
                                step="7.2_template_rewriting",
                                kind="PHRASE_COMPRESSED",
                                original_snippet=old_txt,
                                modified_snippet=compressed_text,
                                reason="template_based_reduction",
                            )
                        )

            unit.text = compressed_text.strip()
            if unit.text:
                processed_units.append(unit)

        return processed_units, changes
