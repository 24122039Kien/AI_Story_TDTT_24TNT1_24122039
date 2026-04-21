from __future__ import annotations

from dataclasses import asdict

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_game_service
from app.services.game_service import GameService

router = APIRouter(prefix="/debug", tags=["debug"])


@router.get("/state/{session_id}")
def debug_get_full_state(
    session_id: str,
    game_service: GameService = Depends(get_game_service),
) -> dict:
    try:
        if not game_service.session_exists(session_id):
            raise HTTPException(
                status_code=404,
                detail=f"Không tìm thấy session: {session_id}",
            )

        game_state = game_service.get_game_state(session_id)
        return asdict(game_state)
    except HTTPException:
        raise
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))