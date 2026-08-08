"""Integration tests for /v1/optimize API Gateway endpoint functions."""

from prompt_compiler.apps.api.main import OptimizeRequest, health, optimize_prompt


def test_optimize_endpoint_returns_valid_payload() -> None:
    request = OptimizeRequest(
        prompt="Hi, could you please explain RAG in detail, I am a beginner. Give me Python example.",
        preserve_code=True,
        max_risk_threshold=0.3,
    )
    response = optimize_prompt(request)

    assert response.original_prompt == request.prompt
    assert "explain RAG" in response.optimized_prompt
    assert response.reduction_percentage > 0.0
    assert response.validation.is_safe is True
    assert response.fallback_used is False


def test_health_endpoint() -> None:
    res = health()
    assert res["status"] == "ok"
    assert res["llm_usage"] == "none"
