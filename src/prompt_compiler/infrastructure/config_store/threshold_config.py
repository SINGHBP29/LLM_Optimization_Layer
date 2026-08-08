"""Configuration Store: Threshold Config."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ThresholdConfig:
    """Score thresholds for Decision Engine and Risk Validation."""

    keep_score_threshold: float = 0.60
    compress_score_threshold: float = 0.35
    max_allowed_risk_score: float = 0.30
