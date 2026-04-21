from __future__ import annotations

from google import genai

from app.ai.base import BaseTextModelProvider, GenerationRequest, GenerationResponse
from app.config import settings


class GeminiProvider(BaseTextModelProvider):
    def __init__(self, model_name: str = "gemini-2.5-flash"):
        if not settings.gemini_api_key:
            raise ValueError("Thiếu GEMINI_API_KEY trong môi trường.")

        self.model_name = model_name
        self.client = genai.Client(api_key=settings.gemini_api_key)

    def generate(self, request: GenerationRequest) -> GenerationResponse:
        try:
            prompt = (
                f"{request.system_prompt}\n\n"
                f"{request.user_prompt}"
            )

            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
            )

            text = getattr(response, "text", "") or ""

            return GenerationResponse(
                text=text,
                model_name=self.model_name,
                raw=None,
            )

        except Exception as e:
            print("🔥 GEMINI ERROR:", e)  # 👈 QUAN TRỌNG
            raise
