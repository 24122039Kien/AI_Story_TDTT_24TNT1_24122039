from __future__ import annotations

from app.ai.base import BaseTextModelProvider
from app.ai.providers.gemini_provider import GeminiProvider
from app.ai.providers.grok_provider import GrokProvider
from app.ai.providers.openai_provider import OpenAIProvider
from app.ai.providers.ollama_provider import OllamaProvider
from app.ai.providers.groq_provider import GroqProvider


def get_text_provider(provider_name: str, model_name: str) -> BaseTextModelProvider:
    provider_name = provider_name.lower().strip()

    if provider_name == "openai":
        return OpenAIProvider(model_name=model_name)

    if provider_name == "gemini":
        return GeminiProvider(model_name=model_name)

    if provider_name == "grok":
        return GrokProvider(model_name=model_name)

    if provider_name == "ollama":
        return OllamaProvider(model_name=model_name)
    if provider_name == "groq":
        return GroqProvider(model_name=model_name)
    raise ValueError(f"Unsupported provider: {provider_name}")