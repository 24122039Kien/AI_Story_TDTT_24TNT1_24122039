from __future__ import annotations

from app.domain.models import GameState


def _bullet_list(items: list[str], empty_text: str, limit: int | None = None) -> str:
    values = [str(x).strip() for x in items if str(x).strip()]
    if limit is not None:
        values = values[:limit]

    if not values:
        return f"- {empty_text}"

    return "\n".join(f"- {x}" for x in values)


def build_story_memory_block(game_state: GameState) -> str:
    recent_events = list(getattr(game_state.story_memory, "recent_events", []))
    important_facts = list(getattr(game_state.story_memory, "important_facts", []))

    return f"""
TRÍ NHỚ NGẮN HẠN:
{_bullet_list(recent_events[-6:], "chưa có diễn biến gần đây", limit=6)}

TRÍ NHỚ DÀI HẠN:
{_bullet_list(important_facts[-8:], "chưa có sự thật quan trọng", limit=8)}
""".strip()


def build_npc_memory_block(game_state: GameState, limit_npcs: int = 4) -> str:
    npcs = list(getattr(game_state, "npcs", []))

    if not npcs:
        return "NPC ĐÃ BIẾT:\n- chưa có NPC đáng chú ý"

    lines: list[str] = []
    for npc in npcs[:limit_npcs]:
        short_term_items = list(getattr(npc.memory, "short_term", [])[-2:])
        long_term_items = list(getattr(npc.memory, "long_term_facts", [])[-1:])
        memory_bits = short_term_items + long_term_items
        memory_text = "; ".join(memory_bits) if memory_bits else "không có"

        lines.append(f"- {npc.name} ({npc.role}): {memory_text}")

    return "NPC ĐÃ BIẾT:\n" + "\n".join(lines)


def build_quest_block(game_state: GameState) -> str:
    quests = list(getattr(game_state, "dynamic_quests", []))

    if not quests:
        return "NHIỆM VỤ:\n- chưa có nhiệm vụ"

    lines = []
    for quest in quests[:5]:
        summary = getattr(quest, "summary", "") or "chưa có tóm tắt"
        lines.append(
            f"- {quest.title}: {summary} (trạng thái: {quest.status})"
        )

    return "NHIỆM VỤ:\n" + "\n".join(lines)


def build_full_memory_context(game_state: GameState) -> str:
    return "\n\n".join(
        [
            build_story_memory_block(game_state),
            build_npc_memory_block(game_state),
            build_quest_block(game_state),
        ]
    )