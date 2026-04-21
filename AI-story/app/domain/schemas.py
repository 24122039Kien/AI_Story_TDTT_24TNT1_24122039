from __future__ import annotations

from typing import List
from pydantic import BaseModel, Field


class StartGameRequest(BaseModel):
    world_id: str = Field(..., min_length=1)
    player_name: str = Field(..., min_length=1, max_length=50)

    background: str = Field(..., min_length=1)
    personality_traits: List[str] = []
    virtues: List[str] = []
    flaws: List[str] = []
    fears: List[str] = []
    goals: List[str] = []


class StartGameResponse(BaseModel):
    session_id: str
    message: str


class ActionRequest(BaseModel):
    session_id: str
    action_type: str
    content: str = Field(..., min_length=1)


class TurnResponse(BaseModel):
    narrative: str
    choices: List[str]
    state_changes: List[str]


class GameStateResponse(BaseModel):
    session_id: str
    world_name: str
    player_name: str
    location: str
    current_objective: str
    turn_count: int
    hp: int
    stamina: int
    stress: int