from __future__ import annotations

from app.domain.models import GameState


class ShortTermMemoryManager:
    def __init__(self, max_events: int = 10):
        self.max_events = max_events

    def add_event(self, game_state: GameState, event: str) -> None:
        clean_event = event.strip()
        if not clean_event:
            return

        game_state.story_memory.recent_events.append(clean_event)
        self._trim(game_state)

    def add_events(self, game_state: GameState, events: list[str]) -> None:
        for event in events:
            self.add_event(game_state, event)

    def get_recent_events(self, game_state: GameState) -> list[str]:
        return list(game_state.story_memory.recent_events)

    def clear(self, game_state: GameState) -> None:
        game_state.story_memory.recent_events.clear()

    def _trim(self, game_state: GameState) -> None:
        if len(game_state.story_memory.recent_events) > self.max_events:
            game_state.story_memory.recent_events = game_state.story_memory.recent_events[-self.max_events:]