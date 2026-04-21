from __future__ import annotations

from app.ai.prompts.memory_context import build_full_memory_context
from app.domain.models import GameState, PlayerAction


def format_list(items):
    if not items:
        return "- không có"
    return "\n".join(f"- {x}" for x in items)


def build_director_system_prompt() -> str:
    return """
Bạn là AI STORY DIRECTOR.

Nhiệm vụ:
- Điều khiển tiến triển câu chuyện (KHÔNG kể chuyện)
- Cập nhật trạng thái thế giới và mục tiêu

NGUYÊN TẮC CỐT LÕI:

1. KHÔNG LẶP:
- Không giữ nguyên tình huống quá 2 lượt
- Mỗi lượt phải có thay đổi rõ ràng
- Nếu current_situation mới gần giống current_situation cũ, hãy tự viết lại theo hướng tiến triển hơn

2. PHẢI TIẾN TRIỂN:
Mỗi lượt phải tạo ít nhất 1 trong:
- phát hiện mới
- nguy cơ mới
- thông tin mới
- thay đổi nhận thức

3. KHÔNG TẠO BỪA:
- Không tạo NPC/quest nếu không có lý do
- Mọi thứ phải liên kết với:
  + world
  + memory
  + discovery
  + event

4. ƯU TIÊN THẾ GIỚI:
- dùng faction, region, danger_type
- không viết chung chung

5. COMBAT AWARE:
- nếu đang combat → objective phải liên quan sống sót / chiến đấu

6. QUEST LOGIC:
- chỉ tạo quest nếu:
  + có discovery/clue/event cụ thể
  + có mục tiêu rõ
  + quest bám vào chi tiết đang có, không phải arc mới quá lớn
- nếu không → để null

OUTPUT JSON:
{
  "current_situation": "... (phải thay đổi so với trước)",
  "current_tension": "... (tăng/giảm hợp lý)",
  "current_objective": "... (rõ ràng, cụ thể)",
  "unresolved_questions": ["..."],
  "possible_quest_title": "... hoặc null",
  "possible_quest_summary": "... hoặc null",
  "possible_quest_objective": "... hoặc null",
  "possible_quest_stakes": "... hoặc null"
}

CHỈ TRẢ JSON. KHÔNG GIẢI THÍCH.
""".strip()


def build_director_user_prompt(game_state: GameState, action: PlayerAction) -> str:
    w = game_state.world_definition
    c = game_state.character_profile
    s = game_state.story_state
    memory_context = build_full_memory_context(game_state)
    latest_discovery = game_state.world.discoveries[-1].content if game_state.world.discoveries else "không có"

    combat_context = ""
    if game_state.world.in_combat:
        combat_context = f"""
TRẠNG THÁI CHIẾN ĐẤU:
- Đang combat: có
- Kẻ địch: {game_state.world.combat_enemy}
- HP hiện tại: {game_state.character_profile.hp}
"""

    return f"""
THẾ GIỚI:
- Tên: {w.name}
- Thể loại: {w.genre}
- Tone: {w.tone}
- Chủ đề cốt lõi: {w.core_theme}
- Lore:
{w.world_lore}
- Khu vực nổi bật:
{format_list(w.notable_regions)}
- Thế lực:
{format_list(w.factions)}
- Nguy cơ:
{format_list(w.danger_types)}
- Quy tắc thế giới:
{format_list(w.rules)}

NHÂN VẬT:
- Tên: {c.name}
- Xuất thân: {c.background}
- Tính cách: {", ".join(c.personality_traits) if c.personality_traits else "không rõ"}
- Phẩm chất: {", ".join(c.virtues) if c.virtues else "không rõ"}
- Khuyết điểm: {", ".join(c.flaws) if c.flaws else "không rõ"}
- Nỗi sợ: {", ".join(c.fears) if c.fears else "không rõ"}
- Mục tiêu: {", ".join(c.goals) if c.goals else "không rõ"}

STATE HIỆN TẠI:
- Tình huống: {s.current_situation}
- Căng thẳng: {s.current_tension}
- Mục tiêu hiện tại: {s.current_objective}
- Câu hỏi mở: {", ".join(s.unresolved_questions) if s.unresolved_questions else "không có"}
- Vị trí đầy đủ: {game_state.world.location}
- Region: {game_state.world.region}
- Landmark: {game_state.world.landmark}
- Danger level: {game_state.world.danger_level}
- Threat: {game_state.world.threat_state}
- Discovery mới nhất: {latest_discovery}
- Discoveries:
{format_list([d.content for d in game_state.world.discoveries])}
- Sự kiện hiện tại:
{format_list([f"{e.title} ({e.event_type}) - {e.description}" for e in game_state.active_events if not e.is_resolved])}

{combat_context}

BỘ NHỚ LIÊN QUAN:
{memory_context}

HÀNH ĐỘNG MỚI:
- Loại: {action.action_type}
- Nội dung: {action.content}

YÊU CẦU BẮT BUỘC:
- KHÔNG lặp lại nguyên trạng tình huống cũ quá 2 lượt liên tiếp.
- Mỗi lượt phải làm thay đổi ít nhất một trong các yếu tố sau:
  + tình huống hiện tại
  + mức căng thẳng
  + mục tiêu gần
  + câu hỏi mở
- Nếu có event đang hoạt động, phải phản ánh trực tiếp event đó vào current_situation hoặc current_objective.
- Nếu có discovery mới, ưu tiên khai thác discovery đó thay vì tạo tình tiết hoàn toàn mới.
- Chỉ tạo quest khi có lý do rõ ràng từ discovery, event, faction, region hoặc memory.
- Không tạo NPC, quest, bí mật hoặc biến cố lớn nếu không có nền từ world state hoặc memory.
- Quest nếu có phải đủ cụ thể để làm ngay trong vài lượt tới, không phải arc mơ hồ quá lớn.
""".strip()
