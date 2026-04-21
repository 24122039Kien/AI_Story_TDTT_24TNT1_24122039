from __future__ import annotations

import random

from app.domain.models import GameState, WorldEvent
from app.domain.models import DynamicQuest
import uuid

class EventResolver:
    def _sync_story_state_from_event(self, game_state: GameState, event: WorldEvent, objective: str) -> None:
        game_state.story_state.current_situation = event.description.strip()
        game_state.story_state.current_tension = (
            f"{event.title} đang gây áp lực trực tiếp lên tình hình hiện tại."
        )
        game_state.story_state.current_objective = objective
        game_state.story_state.current_location_hint = game_state.world.location
        game_state.story_state.current_time_context = game_state.world.time_of_day

    def resolve_events(self, game_state: GameState) -> list[str]:
        results: list[str] = []

        for event in game_state.active_events:
            if event.is_resolved:
                continue

            if event.event_type == "combat":
                if game_state.world.in_combat:
                    event.is_resolved = True
                    continue
                results += self._resolve_combat(game_state, event)

            elif event.event_type == "ambush":
                results += self._resolve_ambush(game_state, event)

            elif event.event_type == "clue":
                results += self._resolve_clue(game_state, event)

            event.is_resolved = True

        return results

    # ---------- COMBAT ----------
    def _resolve_combat(self, game_state: GameState, event: WorldEvent) -> list[str]:
        ws = game_state.world

        ws.in_combat = True
        ws.combat_enemy = event.title
        self._sync_story_state_from_event(
            game_state,
            event,
            objective="Sống sót và xử lý mối đe dọa đang tấn công trực diện.",
        )

        return [
            f"⚔️ {event.title} xuất hiện!",
            "Bạn đang trong chiến đấu. Bạn sẽ làm gì?",
            "- attack (tấn công)",
            "- defend (phòng thủ)",
            "- flee (chạy trốn)",
            "- use_item (dùng vật phẩm)",
        ]

    # ---------- AMBUSH ----------
    def _resolve_ambush(self, game_state: GameState, event: WorldEvent) -> list[str]:
        player = game_state.character_profile
        logs = []
        self._sync_story_state_from_event(
            game_state,
            event,
            objective="Ổn định thương tích và xác định nguồn phục kích trước khi tiến thêm.",
        )

        damage = random.randint(5, 15)
        player.hp -= damage

        # Mô tả phục kích đa dạng
        ambush_desc = random.choice([
            f"🏹 Bất ngờ! Từ bóng tối, {event.title}. "
            f"Mũi tên (hoặc lưỡi dao) cắm vào vai bạn, gây {damage} sát thương.",
            f"🌑 Một cú đánh từ phía sau không kịp phòng bị. {event.title}. "
            f"Bạn mất {damage} HP, loạng choạng tìm chỗ núp.",
            f"⚡ {event.title}! Kẻ tấn công lao ra từ đống đổ nát, "
            f"không một tiếng động. Bạn chỉ kịp đỡ một phần, vết thương {damage} máu."
        ])
        logs.append(ambush_desc)

        if player.hp <= 0:
            logs.append(
                "💀 Cú đánh quá hiểm. Cơ thể bạn đổ gục xuống đất lạnh. "
                "Mọi thứ nhạt nhòa… đây là điểm kết thúc."
            )
        else:
            logs.append(
                "😤 Bạn lắc đầu tỉnh táo, rút lui vào khe đá. "
                "Mặc dù bị thương, bạn vẫn còn đủ ý chí để bước tiếp."
            )

        return logs

    # ---------- CLUE ----------
    def _resolve_clue(self, game_state: GameState, event: WorldEvent) -> list[str]:
        logs = []
        self._sync_story_state_from_event(
            game_state,
            event,
            objective="Lần theo manh mối mới xuất hiện để mở rộng hiểu biết về khu vực.",
        )

        # Tạo quest với tiêu đề giàu chất kể chuyện
        discovery_text = event.related_discovery
        if not discovery_text:
            discovery_text = "một dấu vết bí ẩn"

        quest_title = f"Truy tìm bí mật: {discovery_text[:50]}..."

        if not any(q.title == quest_title for q in game_state.dynamic_quests):
            game_state.dynamic_quests.append(
                DynamicQuest(
                    quest_id=str(uuid.uuid4()),
                    title=quest_title,
                    summary=f"Manh mối liên quan đến: {discovery_text}",
                    origin="event_clue",
                    objective="Lần theo dấu vết để khám phá sự thật",
                    stakes="Chưa rõ – có thể là cơ hội hoặc hiểm nguy",
                    status="active",
                    related_npcs=[],
                    tags=["clue", "event_generated"],
                )
            )

        # Mô tả phát hiện manh mối sinh động
        clue_msg = random.choice([
            f"🔍 Bạn cúi xuống, lật từng lớp đất đá. {event.description} "
            f"Những mảnh ghép bắt đầu khớp với nhau. Nhiệm vụ mới đã ghi vào nhật ký: {quest_title}",
            f"📜 Một luồng sáng lóe lên từ vật thể lạ. {event.description} "
            f"Bạn cảm thấy như có bàn tay vô hình chỉ đường. Quest được kích hoạt: {quest_title}",
            f"🧩 Không phải ngẫu nhiên bạn tìm thấy thứ này. {event.description} "
            f"Đây chính là đầu mối bạn cần. Hãy theo dấu. Nhiệm vụ: {quest_title}"
        ])
        logs.append(clue_msg)

        # Thêm gợi ý về phần thưởng hoặc hướng đi
        logs.append(
            "✨ Hãy tra cứu nhật ký nhiệm vụ để biết thêm chi tiết. "
            "Mỗi manh mối có thể dẫn đến kho báu, sự thật, hoặc hiểm nguy chưa lường."
        )

        return logs