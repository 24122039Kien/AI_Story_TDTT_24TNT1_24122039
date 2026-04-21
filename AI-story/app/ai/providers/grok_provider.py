from __future__ import annotations

from openai import OpenAI

from app.ai.base import BaseTextModelProvider, GenerationRequest, GenerationResponse
from app.config import settings


class GrokProvider(BaseTextModelProvider):
    def __init__(self, model_name: str = "grok-3-mini"):
        if not settings.xai_api_key:
            raise ValueError("Thiếu XAI_API_KEY trong môi trường.")

        self.model_name = model_name
        self.client = OpenAI(
            api_key=settings.xai_api_key,
            base_url=settings.xai_base_url,
        )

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