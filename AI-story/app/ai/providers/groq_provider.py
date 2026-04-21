from __future__ import annotations

import os
from groq import Groq

from app.ai.base import BaseTextModelProvider, GenerationRequest, GenerationResponse


class GroqProvider(BaseTextModelProvider):
    def __init__(self, model_name: str = "llama-3.3-70b-versatile"):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("Thiếu GROQ_API_KEY trong môi trường.")

        self.model_name = model_name
        self.client = Groq(api_key=api_key)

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
            raw=None,
        )