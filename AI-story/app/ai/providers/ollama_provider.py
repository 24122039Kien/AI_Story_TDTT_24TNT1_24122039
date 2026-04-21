from __future__ import annotations

import requests

from app.ai.base import BaseTextModelProvider, GenerationRequest, GenerationResponse


class OllamaProvider(BaseTextModelProvider):
    def __init__(
        self,
        model_name: str = "qwen2.5:3b",
        base_url: str = "http://127.0.0.1:11434",
    ):
        self.model_name = model_name
        self.base_url = base_url.rstrip("/")

    def generate(self, request: GenerationRequest) -> GenerationResponse:
        prompt = (
            f"{request.system_prompt}\n\n"
            f"{request.user_prompt}"
        )

        response = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model_name,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": request.temperature,
                    "num_predict": request.max_tokens,
                },
            },
            timeout=120,
        )

        response.raise_for_status()
        data = response.json()

        text = data.get("response", "") or ""

        return GenerationResponse(
            text=text,
            model_name=self.model_name,
            raw=data,
        )