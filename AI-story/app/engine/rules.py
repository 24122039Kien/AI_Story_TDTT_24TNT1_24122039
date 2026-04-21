from __future__ import annotations

from app.domain.enums import ActionType
from app.domain.models import GameState, PlayerAction


ALLOWED_ACTION_TYPES = {
    ActionType.EXPLORE.value,
    ActionType.TALK.value,
    ActionType.TAKE_ITEM.value,
    ActionType.USE_ITEM.value,
    ActionType.ATTACK.value,
}


def validate_action(action: PlayerAction) -> None:
    if action.action_type not in ALLOWED_ACTION_TYPES:
        raise ValueError(f"Action type không hợp lệ: {action.action_type}")

    if not action.content or not action.content.strip():
        raise ValueError("Action content không được để trống")


def advance_time(current: str) -> str:
    normalized = (current or "").strip().lower()

    if normalized in {"morning", "buổi sáng", "sáng"}:
        return "buổi chiều"

    if normalized in {"afternoon", "buổi chiều", "chiều"}:
        return "ban đêm"

    if normalized in {"night", "ban đêm", "đêm"}:
        return "buổi sáng"

    if normalized in {"ban ngày", "ngày"}:
        return "ban đêm"

    return "buổi sáng"


def mark_flag(game_state: GameState, flag_name: str, value: bool = True) -> None:
    game_state.world.flags[flag_name] = value