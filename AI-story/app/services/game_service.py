from __future__ import annotations
import uuid
import random
from app.ai.factory import get_text_provider
from app.config import settings
from app.domain.models import (
    GameState,
    NPC,
    NPCMemory,
    NPCPersonality,
    PlayerAction,
    StoryMemory,
    TurnResult,
    WorldState,
    WorldDefinition,
    CharacterProfile,
    StoryState,
    DynamicQuest,
)
from app.services.world_openings import get_world_opening
from app.engine.game_engine import GameEngine
from app.memory.long_term import LongTermMemoryManager
from app.memory.npc_memory import NPCMemoryManager
from app.memory.short_term import ShortTermMemoryManager
from app.memory.summarizer import MemorySummarizer
from app.storage.json_repository import JsonSaveRepository
from app.storage.save_repository import BaseSaveRepository
from app.services.story_pipeline import StoryPipeline
from app.engine.rules import validate_action
from app.services.director_validator import DirectorValidator
from app.services.world_definitions import load_world, list_worlds
from app.engine.event_engine import EventEngine
from app.engine.event_resolver import EventResolver
import uuid
from app.domain.models import Item
from app.engine.loot_engine import LootEngine
class GameService:
    def __init__(
        self,
        repository: BaseSaveRepository | None = None,
    ):
        self.repository = repository or JsonSaveRepository(save_dir=settings.save_dir)
        provider = get_text_provider(
            provider_name=settings.text_provider,
            model_name=settings.text_model,
        )
        self.director_validator = DirectorValidator()

        print(f"🤖 Using AI Provider: {settings.text_provider} | Model: {settings.text_model}")

        self.story_pipeline = StoryPipeline(provider=provider)
        self.game_engine = GameEngine()

        self.short_term_memory = ShortTermMemoryManager(max_events=10)
        self.long_term_memory = LongTermMemoryManager()
        self.npc_memory = NPCMemoryManager()
        self.summarizer = MemorySummarizer(summary_trigger_count=8)
        self.event_engine = EventEngine()
        self.event_resolver = EventResolver()
        self.loot_engine = LootEngine()
    def start_new_game(self, request_data: dict) -> GameState:
        session_id = str(uuid.uuid4())
        world_definition = self._load_world_definition(request_data["world_id"])

        character_profile = CharacterProfile(
            name=request_data["player_name"],
            background=request_data["background"],
            personality_traits=request_data.get("personality_traits", []),
            virtues=request_data.get("virtues", []),
            flaws=request_data.get("flaws", []),
            fears=request_data.get("fears", []),
            goals=request_data.get("goals", []),
            hp=100,
            stamina=100,
            hunger=0,
            thirst=0,
            stress=10,
            reputation=0,
        )

        opening = get_world_opening(world_definition.world_id)

        location = opening.location

        story_state = StoryState(
            current_situation=opening.current_situation_template.format(
                character_name=character_profile.name,
                location=location,
                world_name=world_definition.name,
            ),
            current_tension=opening.current_tension,
            current_objective=opening.current_objective,
            current_location_hint=location,
            current_time_context="ban ngày",
            active_threads=opening.active_threads,
            unresolved_questions=opening.unresolved_questions,
            recent_story_beats=[
                opening.recent_story_beat_template.format(
                    character_name=character_profile.name,
                    location=location,
                )
            ],
        )

        game_state = GameState(
            session_id=session_id,
            world_definition=world_definition,
            character_profile=character_profile,
            story_state=story_state,
            dynamic_quests=[],
            npcs=self._build_initial_npcs(),
            inventory=self._build_initial_inventory(),
            world=WorldState(
                location=location,

                region = world_definition.notable_regions[0] if world_definition.notable_regions else location,  # tạm thời
                landmark="khu vực ban đầu",

                danger_level=1,
                discoveries=[],

                flags={},
                time_of_day="ban ngày",
            ),
            story_memory=StoryMemory(
                recent_events=[
                opening.recent_event_template.format(location=location)
            ],
                important_facts=[
                    f"Thế giới hiện tại là {world_definition.name}.",
                    f"Nhân vật chính là {character_profile.name}, xuất thân: {character_profile.background}.",
                    opening.important_fact_template.format(
                        world_name=world_definition.name,
                        location=location,
                    ),
            ],
            ),
            turn_count=0,
        )

        self.repository.save(game_state)
        return game_state

    def process_turn(self, session_id: str, action_type: str, content: str) -> TurnResult:
        game_state = self.repository.load(session_id)

        action = PlayerAction(
            action_type=action_type,
            content=content,
        )
        validate_action(action)
        if game_state.world.in_combat:
            combat_logs = self._handle_combat_turn(game_state, action)

            turn_result = TurnResult(
                narrative="\n".join(combat_logs),
                choices=["attack", "defend", "flee", "use_item"],
                state_changes=combat_logs,
            )

            self._update_story_memory(game_state, action, turn_result)
            self._update_npc_memory(game_state, action, turn_result)
            self.repository.save(game_state)

            return turn_result
        # 1. Apply action từ game engine
        state_changes = self.game_engine.apply_action(game_state, action)

        # 2. World progression + summarizer
        self._run_summarizer_if_needed(game_state)
        self._apply_world_progression(game_state)

        # 3. Generate + attach event
        events = self.event_engine.generate_events(game_state)
        for event in events:
            game_state.active_events.append(event)

        game_state.active_events = game_state.active_events[-5:]

        # 4. Resolve event và đưa hậu quả vào state_changes
        event_logs = self.event_resolver.resolve_events(game_state)
        state_changes.extend(event_logs)

        if game_state.world.in_combat:
            game_state.story_state.current_location_hint = game_state.world.location
            game_state.story_state.current_time_context = game_state.world.time_of_day

        # 5. Director chạy sau khi world + event đã cập nhật
        director_output = self.story_pipeline.run_director(game_state, action)
        self._refresh_unresolved_questions(game_state, action)
        director_output = self.director_validator.validate(game_state, director_output)

        # 6. Apply director output vào story state
        game_state.story_state.current_situation = director_output.current_situation
        game_state.story_state.current_tension = director_output.current_tension
        game_state.story_state.current_objective = director_output.current_objective

        combined_questions = (
            game_state.story_state.unresolved_questions
            + director_output.unresolved_questions
        )

        unique_questions = []
        for q in combined_questions:
            if q not in unique_questions:
                unique_questions.append(q)

        game_state.story_state.unresolved_questions = unique_questions[-5:]
        game_state.story_state.current_time_context = game_state.world.time_of_day
        game_state.story_state.current_location_hint = game_state.world.location

        # 7. Nếu director đề xuất quest thì thêm quest
        if (
            director_output.possible_quest_title
            and len(game_state.dynamic_quests) < 2
        ):
            game_state.dynamic_quests.append(
                DynamicQuest(
                    quest_id=str(uuid.uuid4()),
                    title=director_output.possible_quest_title,
                    summary=director_output.possible_quest_summary or "",
                    origin="AI Story Director",
                    objective=director_output.possible_quest_objective or "",
                    stakes=director_output.possible_quest_stakes or "",
                    status="active",
                    related_npcs=[],
                    tags=["dynamic", "ai_generated"],
                )
            )

        # 8. Narrative chạy sau cùng để AI thấy đầy đủ state mới nhất
        narrative_output = self.story_pipeline.run_narrative(game_state, action)

        # 9. Cập nhật beat preview
        beat_preview = self._extract_narrative_preview(
            narrative_output.narrative,
            max_len=120,
        )
        if beat_preview:
            game_state.story_state.active_threads.append(beat_preview)
            game_state.story_state.active_threads = game_state.story_state.active_threads[-5:]

        # 10. Tạo turn result
        turn_result = TurnResult(
            narrative=narrative_output.narrative,
            choices=narrative_output.choices,
            state_changes=state_changes,
        )

        # 11. Update memory sau khi đã có turn_result hoàn chỉnh
        self._update_story_memory(game_state, action, turn_result)
        self._update_npc_memory(game_state, action, turn_result)

        # 12. Giữ số lượng event vừa phải
        game_state.active_events = game_state.active_events[-5:]

        self.repository.save(game_state)
        return turn_result

    def get_game_state(self, session_id: str) -> GameState:
        return self.repository.load(session_id)

    def delete_game(self, session_id: str) -> None:
        self.repository.delete(session_id)

    def session_exists(self, session_id: str) -> bool:
        return self.repository.exists(session_id)

    def _update_story_memory(
        self,
        game_state: GameState,
        action: PlayerAction,
        turn_result: TurnResult,
    ) -> None:
        actor_name = game_state.character_profile.name

        self.short_term_memory.add_event(
            game_state,
            f"{actor_name} thực hiện hành động '{action.action_type}': {action.content}"
        )

        self.short_term_memory.add_events(
            game_state,
            turn_result.state_changes,
        )

        narrative_preview = self._extract_narrative_preview(turn_result.narrative)
        if narrative_preview:
            self.short_term_memory.add_event(
                game_state,
                f"Diễn biến chính liên quan đến {actor_name}: {narrative_preview}"
            )

        self._promote_important_facts(game_state, action, turn_result)

    def _refresh_unresolved_questions(
        self,
        game_state: GameState,
        action: PlayerAction,
    ) -> None:
        questions = list(game_state.story_state.unresolved_questions)

        if action.action_type == "talk":
            self._append_unique(
                questions,
                "Người đối diện thực sự biết gì về khu vực này?"
            )
        world = game_state.world_definition

        if action.action_type == "explore":
            if world.notable_regions:
                self._append_unique(
                    questions,
                    f"Khu vực này có liên quan tới {world.notable_regions[0]} không?"
                )
            else:
                self._append_unique(
                    questions,
                    "Khu vực mới này đang dẫn tới điều gì?"
                )
        if action.action_type == "attack":
            self._append_unique(
                questions,
                "Mối đe dọa này có liên hệ với thế lực lớn nào không?"
            )

        game_state.story_state.unresolved_questions = questions[-5:]

    def _update_npc_memory(
        self,
        game_state: GameState,
        action: PlayerAction,
        turn_result: TurnResult,
    ) -> None:
        if not game_state.npcs:
            return

        if action.action_type == "talk":
            first_npc = game_state.npcs[0]

            self.npc_memory.remember_short_term(
                first_npc,
                f"{game_state.character_profile.name} vừa nói: {action.content}"
            )

            preview = self._extract_narrative_preview(turn_result.narrative)
            if preview:
                self.npc_memory.remember_short_term(
                    first_npc,
                    f"Phản ứng gần đây trong cuộc trò chuyện: {preview}"
                )

    def _run_summarizer_if_needed(self, game_state: GameState) -> None:
        if self.summarizer.should_summarize(game_state):
            self.summarizer.summarize_recent_events(game_state)

    def _promote_important_facts(
        self,
        game_state: GameState,
        action: PlayerAction,
        turn_result: TurnResult,
    ) -> None:
        actor_name = game_state.character_profile.name

        if action.action_type == "talk":
            self.long_term_memory.add_fact(
                game_state,
                f"{actor_name} đã tạo thêm một tương tác hội thoại quan trọng."
            )

        if action.action_type == "explore":
            world_name = game_state.world_definition.name

            self.long_term_memory.add_fact(
                game_state,
                f"{actor_name} đã thăm dò một khu vực trong {world_name}: {action.content}"
            )

        if action.action_type == "attack":
            self.long_term_memory.add_fact(
                game_state,
                f"{actor_name} đã khơi mào một tình huống xung đột."
            )

    def _extract_narrative_preview(self, narrative: str, max_len: int = 160) -> str:
        clean_text = " ".join(narrative.split())
        if not clean_text:
            return ""

        if len(clean_text) <= max_len:
            return clean_text

        return clean_text[:max_len].rstrip() + "..."

    def _append_unique(self, target_list: list[str], value: str) -> None:
        if value not in target_list:
            target_list.append(value)

    def _build_initial_npcs(self) -> list[NPC]:
        return [
            NPC(
                npc_id=str(uuid.uuid4()),
                name="Người Gác Mộ Cũ",
                role="kẻ quan sát im lặng",
                personality=NPCPersonality(
                    traits=["đa nghi", "điềm tĩnh"],
                    speaking_style="ngắn gọn, mơ hồ",
                    moral_alignment="khó đoán",
                ),
                memory=NPCMemory(
                    short_term=[],
                    long_term_facts=[
                        "Hắn luôn quan sát người lạ trước khi tin tưởng."
                    ],
                ),
            )
        ]

    def _load_world_definition(self, world_id: str) -> WorldDefinition:
        return load_world(world_id)
    def _apply_world_progression(self, game_state: GameState) -> None:
        world = game_state.world_definition
        s = game_state.story_state

        # Nếu GameEngine đã đổi time_of_day rồi thì chỉ đồng bộ context
        s.current_time_context = game_state.world.time_of_day

        progression_map = {
            "dark_fantasy": {
                "thread": (
                    "Những vết nứt trên mặt đất rỉ ra thứ ánh sáng đen tối, "
                    "thì thầm những lời nguyền cổ xưa. Ma thuật hoang dã bắt đầu thở."
                ),
                "tension": (
                    "Bóng tối không chỉ siết chặt – nó nhúc nhích, như một sinh vật khổng lồ "
                    "đang thức giấc dưới lớp tro tàn."
                ),
                "objective": None,
            },
            "wasteland": {
                "thread": (
                    "Cồn cát dịch chuyển, lộ ra những bộ xương nửa chôn – dấu tích của kẻ đã chết khát. "
                    "Cuộc chiến sinh tồn trở nên tuyệt vọng hơn từng phút."
                ),
                "tension": None,
                "objective": (
                    "Ưu tiên hàng đầu: tìm nguồn nước ngầm hoặc hơi ẩm trong đất. "
                    "Mỗi giọt nước bây giờ đáng giá hơn cả máu."
                ),
            },
            "noir_city": {
                "thread": (
                    "Bóng người lướt qua sau mỗi khung cửa sổ tối. Một chiếc đèn đường vừa tắt – "
                    "có ai đó đang bóp nghẹt từng nguồn sáng."
                ),
                "tension": (
                    "Cảm giác bị theo dõi không còn là ảo giác. Những con mắt trong bóng tối "
                    "không chỉ nhìn – chúng đang đánh giá bạn."
                ),
                "objective": None,
            },
            "dark_sea": {
                "thread": (
                    "Mặt nước đen kịt bỗng cuộn lên những con sóng bạc đầu không theo quy luật. "
                    "Xa xa, một tiếng còi tàu ma vọng lại – không có con tàu nào ngoài khơi."
                ),
                "tension": (
                    "Đại dương bắt đầu hát, một bài ca trầm đục, và mỗi âm thanh đều bào mòn "
                    "ranh giới giữa thực và ảo."
                ),
                "objective": None,
            },
            "mythic_east": {
                "thread": (
                    "Linh khí xoáy thành những cơn lốc nhỏ, cuốn theo lá khô và ký ức của đất. "
                    "Một chiếc chuông gió trong miếu đổ tự động rung lên – không có gió."
                ),
                "tension": (
                    "Nhân quả trở nên sai lệch: lời nói dối hôm qua có thể trở thành sự thật hôm nay. "
                    "Cảnh giới cũng không còn đáng tin."
                ),
                "objective": None,
            },
            "spirit_realm": {
                "thread": (
                    "Những chiếc đèn lồng giấy trong rừng chuyển sang màu đỏ như máu. "
                    "Cỏ dưới chân mọc ngược, đâm vào mắt cá – chúng đang tìm hơi ấm người sống."
                ),
                "tension": (
                    "Ranh giới hai cõi không còn là đường mờ nữa – nó rách toạc. "
                    "Bạn có thể nhìn thấy những khuôn mặt trắng bệch ngay bên cạnh mình, chờ bạn nhận ra chúng."
                ),
                "objective": None,
            },
            "frozen_north": {
                "thread": (
                    "Băng dưới chân vỡ ra từng mảng, lộ ra những chiếc răng nanh khổng lồ "
                    "cắm sâu trong lớp băng vĩnh cửu. Hơi thở của sinh vật cổ đại phả lên mặt bạn."
                ),
                "tension": (
                    "Cái lạnh không chỉ làm tê liệt thể xác – nó gặm nhấm ký ức, "
                    "khiến bạn quên mất vì sao mình đến đây."
                ),
                "objective": None,
            },
        }

        data = progression_map.get(world.world_id)
        if not data:
            return

        if data["thread"]:
            self._append_unique(s.active_threads, data["thread"])

        if data["tension"]:
            s.current_tension = data["tension"].strip()

        if data["objective"]:
            s.current_objective = data["objective"].strip()

        s.active_threads = s.active_threads[-5:]
    def _handle_combat_turn(self, game_state: GameState, action: PlayerAction) -> list[str]:
        player = game_state.character_profile
        ws = game_state.world

        logs = []
        if ws.combat_enemy:
            game_state.story_memory.recent_events.append(
                f"Nhân vật chính đang giao chiến với {ws.combat_enemy}."
            )
            game_state.story_memory.recent_events = game_state.story_memory.recent_events[-10:]

        # 👉 tính weapon bonus
        best_weapon = max(
            (item for item in game_state.inventory if item.item_type == "weapon"),
            key=lambda x: x.power,
            default=None,
        )

        best_armor = max(
            (item for item in game_state.inventory if item.item_type == "armor"),
            key=lambda x: x.power,
            default=None,
        )

        weapon_bonus = best_weapon.power if best_weapon else 0
        armor = best_armor.power if best_armor else 0

        if action.action_type == "attack":
            damage = random.randint(10, 20) + weapon_bonus
            logs.append(f"Bạn tấn công {ws.combat_enemy} gây {damage} sát thương!")

            if random.random() < 0.5:
                logs.append(f"{ws.combat_enemy} bị đánh bại!")

                # 👉 loot
                loot_items = self.loot_engine.generate_loot(game_state)

                for item in loot_items:
                    game_state.inventory.append(item)
                    logs.append(f"🎁 Bạn nhận được: {item.name} (+{item.power})")

                ws.in_combat = False
                ws.combat_enemy = ""
            else:
                counter = random.randint(5, 15)
                reduced = max(counter - armor, 0)
                player.hp -= reduced
                logs.append(f"Kẻ địch phản công! Bạn mất {reduced} HP (đã giảm bởi giáp).")

        elif action.action_type == "defend":
            logs.append("Bạn phòng thủ, giảm sát thương nhận vào.")
            counter = random.randint(1, 8)
            reduced = max(counter - armor, 0)
            player.hp -= reduced
            logs.append(f"Bạn bị trúng đòn nhẹ: {reduced} HP.")

        elif action.action_type == "flee":
            if random.random() < 0.6:
                logs.append("Bạn chạy thoát thành công!")
                ws.in_combat = False
                ws.combat_enemy = ""
            else:
                logs.append("Bạn không chạy kịp!")
                counter = random.randint(5, 15)
                reduced = max(counter - armor, 0)
                player.hp -= reduced
                logs.append(f"Bạn bị đánh trúng: {reduced} HP.")

        # 👉 THÊM USE ITEM
        elif action.action_type == "use_item":
            potion = next(
                (i for i in game_state.inventory if i.item_type == "consumable" and i.quantity > 0),
                None
            )

            if potion:
                player.hp += potion.power
                potion.quantity -= 1

                logs.append(f"Bạn dùng {potion.name}, hồi {potion.power} HP.")

                if potion.quantity <= 0:
                    game_state.inventory.remove(potion)
            else:
                logs.append("Bạn không có vật phẩm để dùng.")

        else:
            logs.append("Hành động không hợp lệ trong combat.")

        if player.hp <= 0:
            logs.append("💀 Bạn đã chết.")

        return logs
    def _build_initial_inventory(self) -> list[Item]:
        # 1. Vũ khí (weapon) - 25 loại
        inventory = []
        weapons = [
            ("Kiếm gỉ sét", 5, 1), ("Dao găm sắc lẻm", 7, 1), ("Cung ngắn đơn sơ", 6, 1),
            ("Rìu chiến nứt cán", 8, 1), ("Giáo dài", 7, 1), ("Chùy sắt", 9, 1),
            ("Đinh ba rỉ", 6, 1), ("Phi tiêu sắt", 4, 5), ("Súng hỏa mai cũ", 12, 1),
            ("Liềm tử thần", 8, 1), ("Song đao ngắn", 7, 1), ("Mác", 6, 1),
            ("Quạt sắt", 5, 1), ("Xà gạc", 7, 1), ("Chày gỗ cứng", 4, 1),
            ("Lưỡi lê", 6, 1), ("Cung nỏ", 7, 1), ("Tên lửa thô sơ", 9, 2),
            ("Kiếm ngắn răng cưa", 7, 1), ("Búa tạ", 10, 1), ("Đoản đao", 6, 1),
            ("Thương lao", 5, 3), ("Cung composite", 8, 1), ("Phiến đá sắc", 3, 2),
            ("Mảnh kính vỡ", 2, 3),
        ]
        for name, power, qty in weapons:
            inventory.append(Item(
                item_id=str(uuid.uuid4()),
                name=name,
                item_type="weapon",
                power=power,
                quantity=qty,
            ))

        # 2. Giáp (armor) - 20 loại
        armors = [
            ("Áo rách vá víu", 2, 1), ("Mũ da cũ", 1, 1), ("Áo giáp da", 4, 1),
            ("Giáp mảnh", 6, 1), ("Mũ sắt", 3, 1), ("Găng tay da", 1, 1),
            ("Ủng bọc thép", 2, 1), ("Áo choàng dày", 2, 1), ("Tấm chắn gỗ", 3, 1),
            ("Giáp lưới", 5, 1), ("Mũ trùm đầu", 1, 1), ("Đai lưng bảo hộ", 1, 1),
            ("Áo giáp đồng", 4, 1), ("Khiên da", 2, 1), ("Khiên sắt", 4, 1),
            ("Mão thiếc", 2, 1), ("Yếm da", 3, 1), ("Hộp sọ thú", 1, 1),
            ("Áo bông nhồi", 2, 1), ("Giáp tre", 3, 1),
        ]
        for name, power, qty in armors:
            inventory.append(Item(
                item_id=str(uuid.uuid4()),
                name=name,
                item_type="armor",
                power=power,
                quantity=qty,
            ))

        # 3. Vật phẩm hồi phục (consumable) - 25 loại
        consumables = [
            ("Thuốc hồi phục", 20, 3), ("Băng gạc thảo dược", 10, 2), ("Lương khô", 5, 4),
            ("Rượu thuốc", 15, 2), ("Nước suối thánh", 25, 1), ("Trái cây rừng", 3, 5),
            ("Thịt khô", 8, 3), ("Thuốc mỡ", 12, 2), ("Bình máu", 30, 1),
            ("Nấm hồi sinh", 10, 2), ("Bánh mì đen", 4, 4), ("Sữa dê", 6, 2),
            ("Thuốc bổ", 18, 1), ("Mật ong rừng", 7, 3), ("Linh chi thảo", 15, 1),
            ("Thuốc giảm đau", 8, 2), ("Nước tăng lực", 10, 2), ("Canh xương", 12, 1),
            ("Bột hồi máu", 22, 1), ("Trứng chiên", 5, 3), ("Bánh quy", 3, 5),
            ("Thuốc tiên", 40, 1), ("Trà gừng", 6, 2), ("Cao hổ cốt", 20, 1),
            ("Kim đan", 35, 1),
        ]
        for name, power, qty in consumables:
            inventory.append(Item(
                item_id=str(uuid.uuid4()),
                name=name,
                item_type="consumable",
                power=power,
                quantity=qty,
            ))

        # 4. Phụ kiện / bùa chú (accessory) - 10 loại
        accessories = [
            ("Bùa hộ mệnh thô sơ", 3, 1), ("Nhẫn đồng", 1, 1), ("Dây chuyền răng sói", 2, 1),
            ("Ngọc thạch vụn", 4, 1), ("Lông công thần", 3, 1), ("Mảnh gương chiếu yêu", 5, 1),
            ("Hộp quả tim khô", 2, 1), ("Túi thơm", 1, 1), ("Vòng tay gai", 3, 1),
            ("Móng vuốt thú", 2, 1),
        ]
        for name, power, qty in accessories:
            inventory.append(Item(
                item_id=str(uuid.uuid4()),
                name=name,
                item_type="accessory",
                power=power,
                quantity=qty,
            ))

        # 5. Công cụ (tool) - 15 loại
        tools = [
            ("Đá lửa và mồi", 0, 1), ("Dao rọc giấy", 1, 1), ("Cuốc xẻng nhỏ", 0, 1),
            ("Dây thừng", 0, 2), ("Đuốc", 0, 5), ("Túi đựng nước", 0, 1),
            ("Bản đồ rách", 0, 1), ("La bàn hỏng", 0, 1), ("Kính lúp", 0, 1),
            ("Bộ đồ nghề", 0, 1), ("Lều bạt", 0, 1), ("Chai lọ", 0, 3),
            ("Búa đinh", 1, 1), ("Cưa tay", 1, 1), ("Kìm sắt", 1, 1),
        ]
        for name, power, qty in tools:
            inventory.append(Item(
                item_id=str(uuid.uuid4()),
                name=name,
                item_type="tool",
                power=power,
                quantity=qty,
            ))

        # 6. Nguyên liệu (material) - 5 loại (thêm để đủ 100)
        materials = [
            ("Mảnh vải", 0, 10), ("Gỗ vụn", 0, 15), ("Sắt vụn", 0, 8),
            ("Da thú", 0, 5), ("Thảo mộc khô", 0, 12),
        ]
        for name, power, qty in materials:
            inventory.append(Item(
                item_id=str(uuid.uuid4()),
                name=name,
                item_type="material",
                power=power,
                quantity=qty,
            ))
        return inventory