"""Local FastAPI Gateway adapter exposing prompt cleaning and optimization endpoints."""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from prompt_compiler.core.cleaning import CleaningPolicy, PromptCleaningService
from prompt_compiler.core.domain.policies import OptimizationPolicy
from prompt_compiler.core.metrics import PromptCostEstimate, estimate_prompt_cost
from prompt_compiler.core.pipeline import PromptOptimizationPipeline

app = FastAPI(
    title="Enterprise Prompt Optimization Engine & Compiler API Gateway",
    version="0.2.0",
)
_cleaner = PromptCleaningService()
_pipeline = PromptOptimizationPipeline()


class CompileRequest(BaseModel):
    prompt: str = Field(min_length=1)
    remove_duplicate_sentences: bool = False
    remove_safe_filler_prefixes: bool = False
    input_cost_per_million_tokens: float = Field(default=0.0, ge=0.0)


class AuditChangeModel(BaseModel):
    kind: str
    detail: str


class CompileResponse(BaseModel):
    original_prompt: str
    compiled_prompt: str
    changed: bool
    changes: list[AuditChangeModel]
    code_block_count: int
    metrics: PromptCostEstimate
    cost_notice: str


class OptimizeRequest(BaseModel):
    prompt: str = Field(min_length=1)
    preserve_code: bool = True
    max_risk_threshold: float = Field(default=0.3, ge=0.0, le=1.0)


class PipelineAuditChange(BaseModel):
    step: str
    kind: str
    original_snippet: str
    modified_snippet: str
    reason: str


class ValidationSummary(BaseModel):
    is_safe: bool
    risk_score: float
    risk_reasons: list[str]


class OptimizeResponse(BaseModel):
    original_prompt: str
    optimized_prompt: str
    original_token_count: int
    optimized_token_count: int
    reduction_percentage: float
    fallback_used: bool
    changes: list[PipelineAuditChange]
    validation: ValidationSummary


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "llm_usage": "none"}


@app.post("/v1/compile", response_model=CompileResponse)
def compile_prompt(request: CompileRequest) -> CompileResponse:
    """Legacy compilation endpoint (deterministic prompt cleaning)."""
    policy = CleaningPolicy(
        remove_duplicate_sentences=request.remove_duplicate_sentences,
        remove_safe_filler_prefixes=request.remove_safe_filler_prefixes,
    )
    result = _cleaner.clean(request.prompt, policy)
    metrics = estimate_prompt_cost(
        result.original, result.cleaned, request.input_cost_per_million_tokens
    )
    return CompileResponse(
        original_prompt=result.original,
        compiled_prompt=result.cleaned,
        changed=result.changed,
        changes=[AuditChangeModel(kind=change.kind, detail=change.detail) for change in result.changes],
        code_block_count=len(result.code_blocks),
        metrics=metrics,
        cost_notice=(
            "Token and cost figures are estimates based on regex_lexeme_count_v1 and your "
            "configured input price; provider billing may differ."
        ),
    )


@app.post("/v1/optimize", response_model=OptimizeResponse)
def optimize_prompt(request: OptimizeRequest) -> OptimizeResponse:
    """Full 10-step Prompt Optimization Pipeline endpoint."""
    policy = OptimizationPolicy()
    policy.safety.max_allowed_risk = request.max_risk_threshold
    pipeline = PromptOptimizationPipeline(policy=policy)
    result = pipeline.optimize(request.prompt)

    return OptimizeResponse(
        original_prompt=result.original_prompt,
        optimized_prompt=result.optimized_prompt,
        original_token_count=result.original_token_count,
        optimized_token_count=result.optimized_token_count,
        reduction_percentage=result.reduction_percentage,
        fallback_used=result.fallback_used,
        changes=[
            PipelineAuditChange(
                step=ch.step,
                kind=ch.kind,
                original_snippet=ch.original_snippet,
                modified_snippet=ch.modified_snippet,
                reason=ch.reason,
            )
            for ch in result.changes
        ],
        validation=ValidationSummary(
            is_safe=result.validation.is_safe,
            risk_score=result.validation.risk_score,
            risk_reasons=result.validation.risk_reasons,
        ),
    )
