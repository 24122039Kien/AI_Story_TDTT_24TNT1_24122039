from __future__ import annotations

import json
import re
from difflib import SequenceMatcher

from app.ai.base import GenerationRequest
from app.ai.output_schema import DirectorOutput, NarrativeOutput
from app.ai.parser.story_parser import StoryParser
from app.ai.prompts.director_prompt import (
    build_director_system_prompt,
    build_director_user_prompt,
)
from app.ai.prompts.story_prompt import (
    build_story_system_prompt,
    build_story_user_prompt,
)
from app.ai.repair.story_repairer import StoryRepairer
from app.ai.validators.story_validator import StoryValidator
from app.domain.models import GameState, PlayerAction


class StoryPipeline:
    def __init__(self, provider, fallback_provider=None, debug: bool = True):
        self.provider = provider
        self.fallback_provider = fallback_provider
        self.parser = StoryParser()
        self.validator = StoryValidator()
        self.repairer = StoryRepairer()
        self.debug = debug

    def run_director(self, game_state: GameState, action: PlayerAction) -> DirectorOutput:
        request = GenerationRequest(
            system_prompt=build_director_system_prompt(),
            user_prompt=build_director_user_prompt(game_state, action),
            temperature=0.45,
            max_tokens=600,
        )

        raw_text = self.provider.generate(request).text
        self._debug_pipeline("DIRECTOR RAW", raw_text)

        data = self._safe_json(raw_text, use_fallback=True)
        self._debug_pipeline("DIRECTOR JSON", data)

        if not self.validator.validate_director(data):
            # Thử repair + parse lại trước khi bỏ cuộc
            repaired = self.repairer.repair(raw_text)
            data = self.parser.parse(repaired)
            self._debug_pipeline("DIRECTOR AFTER REPAIR", data)

        if not self.validator.validate_director(data):
            self._debug_pipeline("DIRECTOR INVALID → dùng state cũ", None)
            data = {}

        current_situation = str(
            data.get("current_situation", game_state.story_state.current_situation)
        ).strip()
        current_tension = str(
            data.get("current_tension", game_state.story_state.current_tension)
        ).strip()
        current_objective = str(
            data.get("current_objective", game_state.story_state.current_objective)
        ).strip()

        if self._is_too_similar(current_situation, game_state.story_state.current_situation):
            current_situation = self._build_director_fallback_situation(game_state, action)

        if self._is_too_similar(current_objective, game_state.story_state.current_objective):
            current_objective = self._build_director_fallback_objective(game_state, action)

        return DirectorOutput(
            current_situation=current_situation,
            current_tension=current_tension,
            current_objective=current_objective,
            unresolved_questions=self._normalize_string_list(
                data.get("unresolved_questions", [])
            )[:5],
            possible_quest_title=self._optional_string(data.get("possible_quest_title")),
            possible_quest_summary=self._optional_string(data.get("possible_quest_summary")),
            possible_quest_objective=self._optional_string(data.get("possible_quest_objective")),
            possible_quest_stakes=self._optional_string(data.get("possible_quest_stakes")),
        )

    def run_narrative(self, game_state: GameState, action: PlayerAction) -> NarrativeOutput:
        request = GenerationRequest(
            system_prompt=build_story_system_prompt(),
            user_prompt=build_story_user_prompt(game_state, action),
            temperature=0.7 if not game_state.world.in_combat else 0.45,
            max_tokens=900,
        )

        raw_text = self.provider.generate(request).text
        self._debug_pipeline("RAW AI OUTPUT", raw_text)

        data = self._safe_json(raw_text, use_fallback=True)
        self._debug_pipeline("PARSED JSON", data)

        if not self.validator.validate_narrative(data):
            repaired_text = self.repairer.repair(raw_text)
            self._debug_pipeline("REPAIRED TEXT", repaired_text)
            data = self.parser.parse(repaired_text)
            self._debug_pipeline("PARSED AFTER REPAIR", data)

        if not self.validator.validate_narrative(data):
            self._debug_pipeline("INVALID → TRY EXTRACT", None)
            narrative_text = self.parser.extract_narrative_field_from_text(raw_text).strip()
            choices_list = self.parser.extract_choices_field_from_text(raw_text)
            if narrative_text or choices_list:
                data = {
                    "narrative": narrative_text,
                    "choices": choices_list,
                    "new_npcs": [],
                    "quest_hooks": [],
                }
                self._debug_pipeline("EXTRACTED VIA FIELD", data)
            else:
                data = data or {}

        narrative = str(data.get("narrative", "")).strip()
        choices = self._normalize_choices(data.get("choices", []))
        new_npcs = self._normalize_string_list(data.get("new_npcs", []))
        quest_hooks = self._normalize_string_list(data.get("quest_hooks", []))

        if not narrative:
            narrative = self.parser.extract_narrative_field_from_text(raw_text).strip()

        if not narrative:
            narrative = self._build_narrative_fallback(game_state, action)

        if self._looks_looped_narrative(game_state, narrative):
            narrative = self._build_narrative_fallback(game_state, action)

        choices = self._post_process_choices(game_state, action, choices)
        new_npcs = self._filter_new_npcs(game_state, new_npcs)
        quest_hooks = self._filter_quest_hooks(game_state, quest_hooks)

        self._debug_pipeline(
            "FINAL OUTPUT",
            {
                "narrative": narrative,
                "choices": choices,
                "new_npcs": new_npcs,
                "quest_hooks": quest_hooks,
            },
        )

        return NarrativeOutput(
            narrative=narrative,
            choices=choices[:4],
            new_npcs=new_npcs,
            quest_hooks=quest_hooks,
        )

    def _safe_json(self, text: str, use_fallback: bool = False) -> dict:
        # Bước 1: parse thẳng
        parsed = self.parser.parse(text)
        if isinstance(parsed, dict) and parsed:
            return parsed

        # Bước 2: repair rồi parse lại
        repaired_text = self.repairer.repair(text)
        parsed = self.parser.parse(repaired_text)
        if isinstance(parsed, dict) and parsed:
            self._debug_pipeline("_safe_json: OK sau repair", None)
            return parsed

        # Bước 3: dùng fallback AI để sửa JSON (nếu được cấu hình)
        if use_fallback and self.fallback_provider is not None:
            self._debug_pipeline("_safe_json: gọi fallback AI để repair JSON", None)
            repair_prompt = (
                "Hãy chuyển nội dung sau thành JSON hợp lệ, không giải thích thêm:\n\n" + text
            )
            try:
                repaired = self.fallback_provider.generate(
                    GenerationRequest(
                        system_prompt="Bạn là bộ sửa JSON. Chỉ trả JSON hợp lệ.",
                        user_prompt=repair_prompt,
                        temperature=0.1,
                        max_tokens=800,
                    )
                ).text
                parsed = self.parser.parse(repaired)
                if isinstance(parsed, dict) and parsed:
                    self._debug_pipeline("_safe_json: OK sau fallback AI", None)
                    return parsed
                self._debug_pipeline("_safe_json: fallback AI vẫn không parse được", repaired[:200])
            except Exception as e:
                self._debug_pipeline("_safe_json: fallback AI lỗi exception", str(e))
        elif use_fallback and self.fallback_provider is None:
            self._debug_pipeline("_safe_json: fallback_provider chưa cấu hình — bỏ qua", None)

        self._debug_pipeline("_safe_json: tất cả bước đều thất bại → trả {}", None)
        return {}


    def _debug_pipeline(self, stage: str, data):
        if hasattr(self, "debug") and not self.debug:
            return
        print("\n" + "=" * 20)
        print(f"[PIPELINE DEBUG] {stage}")
        print("-" * 20)

        if isinstance(data, str):
            print(data[:1000])
        else:
            try:
                print(json.dumps(data, indent=2, ensure_ascii=False))
            except Exception:
                print(data)

        print("=" * 20)

    def _normalize_choices(self, choices) -> list[str]:
        normalized: list[str] = []
        if not isinstance(choices, list):
            return normalized

        for item in choices[:4]:
            parsed = self._normalize_single_choice(item)
            if parsed:
                normalized.append(parsed)

        return normalized

    def _normalize_single_choice(self, item) -> str:
        if isinstance(item, str):
            text = item.strip()
            if "choice" not in text:
                return text
            extracted = self._extract_choice_from_string_dict(text)
            return extracted or text

        if isinstance(item, dict):
            if item.get("choice"):
                return str(item["choice"]).strip()
            if item.get("text"):
                return str(item["text"]).strip()

        return ""

    def _extract_choice_from_string_dict(self, text: str) -> str:
        fixed = self.repairer.repair(text)
        parsed = self.parser.parse(fixed)
        if isinstance(parsed, dict):
            if parsed.get("choice"):
                return str(parsed["choice"]).strip()
            if parsed.get("text"):
                return str(parsed["text"]).strip()

        match = re.search(r"[\"']choice[\"']\s*:\s*[\"'](.+?)[\"']\s*(?:,|})", text)
        if match:
            return match.group(1).strip()
        return ""

    def _normalize_string_list(self, value) -> list[str]:
        if not isinstance(value, list):
            return []
        return [str(x).strip() for x in value if str(x).strip()]

    def _optional_string(self, value) -> str | None:
        if value is None:
            return None
        text = str(value).strip()
        return text or None

    def _looks_looped_narrative(self, game_state: GameState, narrative: str) -> bool:
        candidate = self._compact(narrative)
        if not candidate:
            return True

        old_texts = []
        old_texts.extend(game_state.story_state.recent_story_beats[-2:])
        old_texts.extend(game_state.story_memory.recent_events[-2:])
        old_texts.append(game_state.story_state.current_situation)

        for old in old_texts:
            if self._is_too_similar(candidate, old):
                return True

        return False

    def _is_too_similar(self, left: str, right: str, threshold: float = 0.84) -> bool:
        a = self._compact(left)
        b = self._compact(right)
        if not a or not b:
            return False
        if a == b:
            return True
        return SequenceMatcher(None, a, b).ratio() >= threshold

    def _compact(self, text: str) -> str:
        return " ".join(str(text or "").split()).strip().lower()

    def _post_process_choices(
        self,
        game_state: GameState,
        action: PlayerAction,
        choices: list[str],
    ) -> list[str]:
        seen: set[str] = set()
        deduped: list[str] = []

        for choice in choices:
            clean = " ".join(choice.split()).strip()
            key = clean.lower()
            if not clean or key in seen:
                continue
            seen.add(key)
            deduped.append(clean)

        if game_state.world.in_combat:
            combat_choices = [
                "Tấn công trực diện để ép đối thủ lùi lại",
                "Giữ thế phòng thủ và chờ sơ hở",
                "Lùi nửa bước để tìm đường thoát",
                "Dùng ngay một vật phẩm hồi phục hoặc hỗ trợ",
            ]
            return combat_choices

        if len(deduped) < 2:
            return self._build_action_choices(game_state, action)

        return deduped[:4]

    def _build_action_choices(self, game_state: GameState, action: PlayerAction) -> list[str]:
        discovery = game_state.world.discoveries[-1].content if game_state.world.discoveries else "dấu vết mới"
        if action.action_type == "explore":
            return [
                f"Tiến lại gần để kiểm tra kỹ {discovery}",
                "Quan sát toàn khu vực từ vị trí an toàn hơn",
                "Lần theo dấu vết vừa phát hiện để tìm nguồn gốc",
                "Tạm lùi lại và ghi nhớ đường rút lui",
            ]
        if action.action_type == "talk":
            return [
                "Hỏi thẳng về điều bất thường vừa xảy ra",
                "Gài một câu hỏi để thử phản ứng đối phương",
                "Giữ im lặng vài nhịp rồi quan sát thái độ",
                "Đổi chủ đề để dò thêm thông tin gián tiếp",
            ]
        if action.action_type == "attack":
            return [
                "Áp sát để tung đòn tiếp theo",
                "Đổi góc đứng để tránh phản công",
                "Tìm vật che chắn trước khi ra tay nữa",
                "Rút lui một nhịp để đánh giá kẻ địch",
            ]
        return [
            "Quan sát kỹ hơn tình hình xung quanh",
            "Thử một cách tiếp cận thận trọng hơn",
            "Tận dụng manh mối vừa có để tiến thêm một bước",
            "Giữ khoảng cách và đánh giá lại rủi ro",
        ]

    def _filter_new_npcs(self, game_state: GameState, new_npcs: list[str]) -> list[str]:
        if game_state.world.in_combat:
            return []
        if not self._has_supporting_context(game_state):
            return []

        existing_names = {npc.name.strip().lower() for npc in game_state.npcs}
        filtered: list[str] = []
        for name in new_npcs[:1]:
            clean = " ".join(name.split()).strip()
            if len(clean) < 3:
                continue
            if clean.lower() in existing_names:
                continue
            filtered.append(clean)
        return filtered[:1]

    def _filter_quest_hooks(self, game_state: GameState, quest_hooks: list[str]) -> list[str]:
        if not self._has_supporting_context(game_state):
            return []
        filtered: list[str] = []
        for hook in quest_hooks:
            clean = " ".join(hook.split()).strip()
            if len(clean) < 12:
                continue
            filtered.append(clean)
        return filtered[:2]

    def _has_supporting_context(self, game_state: GameState) -> bool:
        unresolved_events = [e for e in game_state.active_events if not e.is_resolved]
        if unresolved_events:
            return True
        if game_state.world.discoveries:
            return True
        return False

    def _build_director_fallback_situation(self, game_state: GameState, action: PlayerAction) -> str:
        if game_state.world.in_combat:
            enemy = game_state.world.combat_enemy or "kẻ địch trước mặt"
            return (
                f"Nhịp chiến đấu dồn dập hơn khi {action.content.lower()} khiến khoảng cách với {enemy} thay đổi. "
                f"Không còn chỗ cho do dự; từng cử động lúc này đều quyết định bạn có giữ được thế chủ động hay không."
            )

        latest_discovery = game_state.world.discoveries[-1].content if game_state.world.discoveries else "dấu hiệu bất thường mới"
        return (
            f"Sau hành động {action.action_type} với ý định '{action.content}', bối cảnh dịch chuyển rõ rệt quanh bạn. "
            f"Trọng tâm lúc này không còn là không khí chung chung nữa mà là {latest_discovery}, thứ đang kéo câu chuyện tiến sang một nhịp mới."
        )

    def _build_director_fallback_objective(self, game_state: GameState, action: PlayerAction) -> str:
        if game_state.world.in_combat:
            return "Giữ mạng, đọc nhịp phản công của đối thủ và tìm một cơ hội kết thúc giao tranh hoặc rút lui an toàn."

        if game_state.world.discoveries:
            latest = game_state.world.discoveries[-1].content
            return f"Ưu tiên kiểm tra và xác minh manh mối mới nhất: {latest}. Đừng mở thêm nhánh khác trước khi hiểu rõ nó."

        if action.action_type == "explore":
            return "Tiến thêm từng bước có kiểm soát, xác định khu vực nguy hiểm nhất và giữ một đường rút lui rõ ràng."

        return game_state.story_state.current_objective

    def _build_narrative_fallback(self, game_state: GameState, action: PlayerAction) -> str:
        if game_state.world.in_combat:
            enemy = game_state.world.combat_enemy or "kẻ địch"
            return (
                f"Khoảng cách giữa bạn và {enemy} co lại trong chớp mắt. Sau hành động '{action.content}', "
                f"nhịp giao tranh đổi khác: hơi thở bạn gấp hơn, tay siết chặt vũ khí hơn, còn đối thủ thì lộ ra một nhịp sơ hở rất ngắn. "
                f"Đây không còn là lúc quan sát khung cảnh; đây là lúc phải quyết định sống sót bằng một động tác chuẩn xác."
            )

        latest_discovery = game_state.world.discoveries[-1].content if game_state.world.discoveries else "một thay đổi khó bỏ qua trong khu vực"
        place = game_state.world.location or game_state.story_state.current_location_hint or "khu vực hiện tại"
        return (
            f"Tại {place}, hành động '{action.content}' không chìm đi vô nghĩa mà kéo theo một chuyển động mới của tình huống. "
            f"Điều đập vào nhận thức của bạn lúc này là {latest_discovery}; nó khiến bầu không khí cũ không còn đứng yên được nữa. "
            f"Bạn hiểu rằng nếu tiếp tục chần chừ, quyền chủ động sẽ rơi vào tay thứ đang ẩn sau dấu hiệu ấy."
        )