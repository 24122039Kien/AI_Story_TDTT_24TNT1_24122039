from __future__ import annotations

from app.ai.base import BaseTextModelProvider, GenerationRequest
from app.ai.prompts.story_prompt import (
    build_story_system_prompt,
    build_story_user_prompt,
)
from app.domain.models import GameState, PlayerAction


class StoryEngine:
    def __init__(self, provider: BaseTextModelProvider):
        self.provider = provider

    def generate_narrative(self, game_state: GameState, action: PlayerAction) -> str:
        request = GenerationRequest(
            system_prompt=build_story_system_prompt(),
            user_prompt=build_story_user_prompt(game_state, action),
            temperature=0.8,
            max_tokens=700,
        )

        try:
            response = self.provider.generate(request)
            return response.text
        except Exception as e:
            raise RuntimeError(f"Lỗi khi sinh narrative từ model: {e}") from e