from __future__ import annotations

from openai import OpenAI

from app.ai.base import BaseTextModelProvider, GenerationRequest, GenerationResponse
from app.config import settings


class OpenAIProvider(BaseTextModelProvider):
    def __init__(self, model_name: str = "gpt-4o-mini"):
        if not settings.openai_api_key:
            raise ValueError("Thiếu OPENAI_API_KEY trong môi trường.")

        self.model_name = model_name
        self.client = OpenAI(api_key=settings.openai_api_key)

    def generate(self, request: GenerationRequest) -> GenerationResponse:
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {"role": "system", "content": request.system_prompt},
                {"role": "user", "content": request.user_prompt},
            ],
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )

        text = response.choices[0].message.content or ""

        return GenerationResponse(
            text=text,
            model_name=self.model_name,
            raw=response.model_dump(),
        )