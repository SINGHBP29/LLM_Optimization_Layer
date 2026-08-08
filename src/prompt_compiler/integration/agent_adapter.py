"""Universal Agent Adapter & Middleware.

Injects Prompt Compiler into ANY coding agent (e.g. Antigravity, AutoGPT, LangChain, LlamaIndex,
VS Code Extension, or custom CLI agent loop) and ANY LLM provider model.
"""

from __future__ import annotations

from typing import Any, Callable
from prompt_compiler.core.domain.models import OptimizationResult
from prompt_compiler.core.pipeline import PromptOptimizationPipeline


class CodingAgentMiddleware:
    """Universal middleware for intercepting and optimizing prompts before LLM execution."""

    def __init__(self, pipeline: PromptOptimizationPipeline | None = None) -> None:
        self.pipeline = pipeline or PromptOptimizationPipeline()

    def optimize_user_prompt(self, raw_prompt: str) -> OptimizationResult:
        """Optimize any prompt type (coding, Q&A, refactoring, context payload)."""
        return self.pipeline.optimize(raw_prompt)

    def wrap_llm_call(
        self,
        llm_callable: Callable[[str], Any],
        raw_prompt: str,
    ) -> tuple[Any, OptimizationResult]:
        """Wrap ANY LLM invocation or agent call with automatic prompt optimization.

        Example:
            >>> middleware = CodingAgentMiddleware()
            >>> response, audit = middleware.wrap_llm_call(openai_client.generate, user_prompt)
        """
        opt_result = self.optimize_user_prompt(raw_prompt)
        llm_response = llm_callable(opt_result.optimized_prompt)
        return llm_response, opt_result
