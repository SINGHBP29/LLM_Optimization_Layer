"""Configuration Store: Rules Config."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RulesConfig:
    """Rules and safety policy configurations."""

    preserve_fenced_code_blocks: bool = True
    preserve_negations: bool = True
    preserve_technical_terms: bool = True
    allow_filler_prefix_removal: bool = True
    allow_duplicate_sentence_removal: bool = True
