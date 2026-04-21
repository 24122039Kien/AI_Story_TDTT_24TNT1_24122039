from __future__ import annotations

from app.domain.models import GameState


class MemorySummarizer:
    def __init__(self, summary_trigger_count: int = 8):
        self.summary_trigger_count = summary_trigger_count

    def should_summarize(self, game_state: GameState) -> bool:
        return len(game_state.story_memory.recent_events) >= self.summary_trigger_count

    def summarize_recent_events(self, game_state: GameState) -> str | None:
        recent_events = game_state.story_memory.recent_events

        if not recent_events:
            return None

        events_to_summarize = recent_events[-5:]
        summary = "Tóm tắt diễn biến gần đây: " + "; ".join(events_to_summarize)

        if summary not in game_state.story_memory.important_facts:
            game_state.story_memory.important_facts.append(summary)

        game_state.story_memory.recent_events = recent_events[-3:]
        return summary