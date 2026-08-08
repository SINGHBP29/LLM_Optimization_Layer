"""Unit tests for universal agent middleware and model router integration."""

from prompt_compiler.integration.agent_adapter import CodingAgentMiddleware
from prompt_compiler.integration.providers.universal_adapter import OpenAICompatibleAdapter
from prompt_compiler.integration.router import ModelRouter


def test_coding_agent_middleware_wraps_any_llm_call() -> None:
    middleware = CodingAgentMiddleware()

    recorded_prompt: list[str] = []

    def mock_llm_call(prompt: str) -> dict[str, str]:
        recorded_prompt.append(prompt)
        return {"response": f"Processed: {prompt}"}

    raw_user_prompt = "Hi, can you please refactor this code to make it clean. Thanks!"
    response, opt_result = middleware.wrap_llm_call(mock_llm_call, raw_user_prompt)

    assert response == {"response": f"Processed: {opt_result.optimized_prompt}"}
    assert "refactor this code" in opt_result.optimized_prompt
    assert "can you please" not in opt_result.optimized_prompt.lower()
    assert recorded_prompt[0] == opt_result.optimized_prompt


def test_model_router_with_openai_adapter() -> None:
    router = ModelRouter()
    adapter = OpenAICompatibleAdapter(client_fn=lambda prompt: f"OpenAI result for: {prompt}")
    router.register_provider("openai", adapter)

    res = router.route("openai", "Explain RAG in simple terms.")
    assert res["status"] == "success"
    assert "OpenAI result for: Explain RAG in simple terms." in res["response"]
