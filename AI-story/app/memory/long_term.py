from __future__ import annotations

from app.domain.models import GameState


class LongTermMemoryManager:
    def add_fact(self, game_state: GameState, fact: str) -> None:
        clean_fact = fact.strip()
        if not clean_fact:
            return

        if clean_fact not in game_state.story_memory.important_facts:
            game_state.story_memory.important_facts.append(clean_fact)

    def add_facts(self, game_state: GameState, facts: list[str]) -> None:
        for fact in facts:
            self.add_fact(game_state, fact)

    def get_facts(self, game_state: GameState) -> list[str]:
        return list(game_state.story_memory.important_facts)

    def remove_fact(self, game_state: GameState, fact: str) -> None:
        if fact in game_state.story_memory.important_facts:
            game_state.story_memory.important_facts.remove(fact)