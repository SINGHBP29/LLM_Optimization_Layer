"""Module H: Output Generator (Step 9: Prompt Reconstruction, Token Counter, Change Summary)."""

from __future__ import annotations

import re
from prompt_compiler.core.domain.models import AuditChange, OptimizationResult, PromptUnit, ValidationResult

_WORD_PATTERN = re.compile(r"\b\w+\b")


class OutputGeneratorModule:
    """Step 9: Output Generator Module."""

    def process(
        self,
        original_prompt: str,
        units: list[PromptUnit],
        changes: list[AuditChange],
        validation: ValidationResult,
        fallback_if_risky: bool = True,
    ) -> OptimizationResult:
        original_tokens = len(_WORD_PATTERN.findall(original_prompt)) or 1

        if fallback_if_risky and not validation.is_safe:
            changes.append(
                AuditChange(
                    step="8.6_fallback",
                    kind="SAFETY_FALLBACK_TRIGGERED",
                    original_snippet="",
                    modified_snippet=original_prompt,
                    reason="Risk score exceeded safety threshold; reverted to original prompt.",
                )
            )
            return OptimizationResult(
                original_prompt=original_prompt,
                optimized_prompt=original_prompt.strip(),
                units=units,
                changes=changes,
                validation=validation,
                original_token_count=original_tokens,
                optimized_token_count=original_tokens,
                reduction_percentage=0.0,
                fallback_used=True,
            )

        # Reconstruct prompt
        reconstructed_parts: list[str] = []
        for u in units:
            text = u.text.strip()
            if text:
                reconstructed_parts.append(text)

        optimized_prompt = " ".join(reconstructed_parts)
        # Normalize double spaces and consecutive newlines
        optimized_prompt = re.sub(r"[ \t]+", " ", optimized_prompt).strip()

        optimized_tokens = len(_WORD_PATTERN.findall(optimized_prompt)) or 1
        reduction = max(
            0.0,
            round(((original_tokens - optimized_tokens) / original_tokens) * 100.0, 2),
        )

        return OptimizationResult(
            original_prompt=original_prompt,
            optimized_prompt=optimized_prompt,
            units=units,
            changes=changes,
            validation=validation,
            original_token_count=original_tokens,
            optimized_token_count=optimized_tokens,
            reduction_percentage=reduction,
            fallback_used=False,
        )
