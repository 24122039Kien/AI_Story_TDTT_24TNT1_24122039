from __future__ import annotations

from app.services.game_service import GameService


def get_game_service() -> GameService:
    try:
        return GameService()
    except Exception as e:
        print("🔥 GET_GAME_SERVICE ERROR:", repr(e))
        raise