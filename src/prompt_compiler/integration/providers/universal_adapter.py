"""Universal Provider Adapters for OpenAI, Anthropic, Gemini, DeepSeek, Ollama, and Custom LLMs."""

from __future__ import annotations

from typing import Any, Callable


class UniversalLLMAdapter:
    """Adapter to connect Prompt Compiler to ANY LLM model or custom client function."""

    def __init__(self, provider_name: str, client_fn: Callable[..., Any]) -> None:
        self.name = provider_name
        self.client_fn = client_fn

    def generate(self, prompt: str, **kwargs: Any) -> dict[str, Any]:
        result = self.client_fn(prompt, **kwargs)
        return {
            "status": "success",
            "provider": self.name,
            "prompt_sent": prompt,
            "response": result,
        }


class OpenAICompatibleAdapter(UniversalLLMAdapter):
    """Adapter for OpenAI, DeepSeek, Azure OpenAI, vLLM, and Ollama APIs."""

    def __init__(self, client_fn: Callable[..., Any], model: str = "gpt-4o") -> None:
        super().__init__(f"OpenAI-Compatible ({model})", client_fn)
        self.model = model


class AnthropicAdapter(UniversalLLMAdapter):
    """Adapter for Anthropic Claude models."""

    def __init__(self, client_fn: Callable[..., Any], model: str = "claude-3-5-sonnet-20241022") -> None:
        super().__init__(f"Anthropic ({model})", client_fn)
        self.model = model


class GoogleGeminiAdapter(UniversalLLMAdapter):
    """Adapter for Google Gemini models."""

    def __init__(self, client_fn: Callable[..., Any], model: str = "gemini-1.5-pro") -> None:
        super().__init__(f"Google Gemini ({model})", client_fn)
        self.model = model
