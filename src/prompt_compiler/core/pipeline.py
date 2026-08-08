"""Prompt Optimization Pipeline Orchestrator (Steps 1 through 9)."""

from __future__ import annotations

from prompt_compiler.core.domain.models import OptimizationResult
from prompt_compiler.core.domain.policies import OptimizationPolicy
from prompt_compiler.core.modules.compression.compressor import CompressionEngineModule
from prompt_compiler.core.modules.decision_engine.engine import DecisionEngineModule
from prompt_compiler.core.modules.nlp_analysis.analyzer import NLPAnalysisModule
from prompt_compiler.core.modules.output_generator.generator import OutputGeneratorModule
from prompt_compiler.core.modules.preprocessing.preprocessor import PreprocessingModule
from prompt_compiler.core.modules.role_intent.classifier import RoleIntentModule
from prompt_compiler.core.modules.scoring.scorer import InformationScoringModule
from prompt_compiler.core.modules.validation.validator import ValidationModule


class PromptOptimizationPipeline:
    """10-Step Enterprise Prompt Optimization Pipeline Orchestrator."""

    def __init__(self, policy: OptimizationPolicy | None = None) -> None:
        self.policy = policy or OptimizationPolicy()
        self.preprocessor = PreprocessingModule()
        self.nlp_analyzer = NLPAnalysisModule()
        self.role_classifier = RoleIntentModule()
        self.scorer = InformationScoringModule(
            weights=self.policy.scoring, thresholds=self.policy.thresholds
        )
        self.decision_engine = DecisionEngineModule(thresholds=self.policy.thresholds)
        self.compressor = CompressionEngineModule()
        self.validator = ValidationModule(safety=self.policy.safety)
        self.generator = OutputGeneratorModule()

    def optimize(self, prompt: str) -> OptimizationResult:
        """Execute Steps 1 to 9 of the Prompt Optimization Pipeline."""
        if not isinstance(prompt, str):
            raise TypeError("prompt must be a string")

        # Step 1 & 2: Input & Preprocessing
        units = self.preprocessor.process(prompt)

        # Step 3: Linguistic NLP Analysis
        units = self.nlp_analyzer.process(units)

        # Step 4: Semantic & Role Identification
        units = self.role_classifier.process(units)

        # Step 5: Information Scoring
        units = self.scorer.process(units)

        # Step 6: Decision Engine
        units = self.decision_engine.process(units)

        # Step 7: Compression Engine
        compressed_units, changes = self.compressor.process(units)

        # Step 8: Validation & Safety Checks
        validation = self.validator.process(units, compressed_units)

        # Step 9: Optimized Prompt Output Generation
        return self.generator.process(
            original_prompt=prompt,
            units=compressed_units,
            changes=changes,
            validation=validation,
            fallback_if_risky=self.policy.safety.fallback_if_risky,
        )
