from __future__ import annotations

from app.domain.models import NPC


class NPCMemoryManager:
    def remember_short_term(self, npc: NPC, event: str, max_events: int = 5) -> None:
        clean_event = event.strip()
        if not clean_event:
            return

        npc.memory.short_term.append(clean_event)
        if len(npc.memory.short_term) > max_events:
            npc.memory.short_term = npc.memory.short_term[-max_events:]

    def remember_long_term(self, npc: NPC, fact: str) -> None:
        clean_fact = fact.strip()
        if not clean_fact:
            return

        if clean_fact not in npc.memory.long_term_facts:
            npc.memory.long_term_facts.append(clean_fact)

    def clear_short_term(self, npc: NPC) -> None:
        npc.memory.short_term.clear()

    def get_short_term(self, npc: NPC) -> list[str]:
        return list(npc.memory.short_term)

    def get_long_term(self, npc: NPC) -> list[str]:
        return list(npc.memory.long_term_facts)