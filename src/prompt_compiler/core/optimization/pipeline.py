from typing import List

from ..optimization.cleaning_service import PromptCleaningService, CleaningPolicy, CleaningResult


class PromptOptimizationPipeline:
    def __init__(self):
        self.cleaning_service = PromptCleaningService()

    def optimize_prompt(self, prompt: str, policy: CleaningPolicy | None = None) -> str:
        # Phase 1: Preprocessing and initial cleaning
        cleaned_result = self.cleaning_service.clean(prompt, policy)
        return cleaned_result.cleaned
