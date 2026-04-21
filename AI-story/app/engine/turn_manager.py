from __future__ import annotations

from app.domain.models import GameState, PlayerAction, TurnResult
from app.engine.game_engine import GameEngine
from app.engine.rules import validate_action
from app.engine.story_engine import StoryEngine
import re


class TurnManager:
    def __init__(self, game_engine: GameEngine, story_engine: StoryEngine):
        self.game_engine = game_engine
        self.story_engine = story_engine

    def run_turn(self, game_state: GameState, action: PlayerAction) -> TurnResult:
        validate_action(action)

        state_changes = self.game_engine.apply_action(game_state, action)
        narrative = self.story_engine.generate_narrative(game_state, action)
        choices = self._extract_choices(narrative)

        return TurnResult(
            narrative=narrative,
            state_changes=state_changes,
            choices=choices,
        )

    def _extract_choices(self, narrative: str) -> list[str]:
    # Tìm block [LỰA CHỌN] trước, chỉ parse trong đó
        block_match = re.search(
            r"\[LỰA CHỌN\](.*?)(?:\[|$)",
            narrative,
            re.IGNORECASE | re.DOTALL
        )
        
        if block_match:
            block = block_match.group(1)
        else:
            # Fallback: lấy toàn bộ text
            block = narrative

        choices = []
        # Match mọi dạng: "1.", "1)", "- ", "* ", "• "
        pattern = re.compile(
            r"^\s*(?:\d+[.\)]\s*|[-*•]\s+)(.+)$",
            re.MULTILINE
        )
        for m in pattern.finditer(block):
            text = m.group(1).strip()
            # Bỏ qua dòng rỗng hoặc quá dài (có thể là narrative lọt vào)
            if text and len(text) < 200:
                choices.append(text)

        return choices[:4]  # Tối đa 4 lựa chọn

    def _normalize_choice_line(self, line: str) -> str:
        numbered_match = re.match(r"^\d+[\.\)]\s*(.+)$", line)
        if numbered_match:
            return numbered_match.group(1).strip()

        bullet_match = re.match(r"^[-\*]\s*(.+)$", line)
        if bullet_match:
            return bullet_match.group(1).strip()

        return ""