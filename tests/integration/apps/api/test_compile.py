from fastapi.encoders import jsonable_encoder

from prompt_compiler.apps.api.main import CompileRequest, compile_prompt, health


def test_compile_returns_comparison_and_transparent_cost_metadata() -> None:
    response = compile_prompt(
        CompileRequest(
            prompt="Please   fix auth.",
            remove_safe_filler_prefixes=True,
            input_cost_per_million_tokens=3.0,
        )
    )

    assert response.original_prompt == "Please   fix auth."
    assert response.compiled_prompt == "fix auth."
    assert response.metrics.estimation_method == "regex_lexeme_count_v1"
    assert "estimates" in response.cost_notice
    assert health() == {"status": "ok", "llm_usage": "none"}
    assert jsonable_encoder(response)["metrics"]["saved_tokens"] > 0
