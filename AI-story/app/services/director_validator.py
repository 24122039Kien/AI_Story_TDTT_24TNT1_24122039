from __future__ import annotations

from difflib import SequenceMatcher

from app.ai.output_schema import DirectorOutput
from app.domain.models import GameState


class DirectorValidator:
    def validate(self, game_state: GameState, director_output: DirectorOutput) -> DirectorOutput:
        world = game_state.world_definition
        previous = game_state.story_state

        director_output.current_situation = self._clean_text(
            director_output.current_situation,
            fallback=previous.current_situation,
        )
        director_output.current_tension = self._clean_text(
            director_output.current_tension,
            fallback=previous.current_tension,
        )
        director_output.current_objective = self._clean_text(
            director_output.current_objective,
            fallback=previous.current_objective,
        )

        if self._too_similar(director_output.current_situation, previous.current_situation):
            director_output.current_situation = self._force_situation_progress(game_state)

        if self._too_similar(director_output.current_objective, previous.current_objective):
            director_output.current_objective = self._force_objective_progress(game_state)

        if len(director_output.current_situation) < 30:
            director_output.current_situation += f" Không khí mang đậm chất {world.tone}."

        questions = [
            q.strip()
            for q in director_output.unresolved_questions[:5]
            if str(q).strip()
        ]

        if world.danger_types:
            hint = f"Mối nguy ở đây có liên quan tới {world.danger_types[0]} không?"
            if hint not in questions:
                questions.append(hint)

        if world.factions:
            hint = f"Có thế lực như {world.factions[0]} đang can thiệp không?"
            if hint not in questions:
                questions.append(hint)

        director_output.unresolved_questions = questions[:5]

        if not self._can_add_new_quest(game_state):
            self._clear_quest_fields(director_output)
        else:
            director_output.possible_quest_title = self._optional_clean(
                director_output.possible_quest_title
            )
            director_output.possible_quest_summary = self._optional_clean(
                director_output.possible_quest_summary
            )
            director_output.possible_quest_objective = self._optional_clean(
                director_output.possible_quest_objective
            )
            director_output.possible_quest_stakes = self._optional_clean(
                director_output.possible_quest_stakes
            )

            if not self._is_valid_quest_candidate(game_state, director_output):
                self._clear_quest_fields(director_output)

        return director_output

    def _can_add_new_quest(self, game_state: GameState) -> bool:
        if len(game_state.dynamic_quests) >= 2:
            return False
        if len(game_state.story_state.unresolved_questions) >= 5:
            return False
        if game_state.turn_count % 2 != 0:
            return False
        if not self._has_supporting_context(game_state):
            return False
        return True

    def _has_supporting_context(self, game_state: GameState) -> bool:
        unresolved_events = [e for e in game_state.active_events if not e.is_resolved]
        if unresolved_events:
            return True
        if game_state.world.discoveries:
            return True
        return False

    def _is_valid_quest_candidate(
        self,
        game_state: GameState,
        director_output: DirectorOutput,
    ) -> bool:
        required_fields = [
            director_output.possible_quest_title,
            director_output.possible_quest_summary,
            director_output.possible_quest_objective,
        ]
        if not all(required_fields):
            return False

        title = director_output.possible_quest_title or ""
        if len(title) < 6:
            return False

        existing_titles = {q.title.strip().lower() for q in game_state.dynamic_quests}
        if title.strip().lower() in existing_titles:
            return False

        context_blob = " ".join(
            [
                *(d.content for d in game_state.world.discoveries[-3:]),
                *(e.title for e in game_state.active_events if not e.is_resolved),
                *(e.description for e in game_state.active_events if not e.is_resolved),
            ]
        ).lower()

        title_blob = " ".join(
            filter(
                None,
                [
                    director_output.possible_quest_title,
                    director_output.possible_quest_summary,
                    director_output.possible_quest_objective,
                    director_output.possible_quest_stakes,
                ],
            )
        ).lower()

        if context_blob:
            overlap = [token for token in title_blob.split() if len(token) > 4 and token in context_blob]
            if not overlap:
                return False

        forbidden = ["bí mật vĩ đại", "thế lực tối cao", "định mệnh thế giới", "cứu thế giới"]
        if any(term in title_blob for term in forbidden):
            return False

        return True

    def _force_situation_progress(self, game_state: GameState) -> str:
        if game_state.world.in_combat:
            enemy = game_state.world.combat_enemy or "kẻ địch"
            return (
                f"Giao tranh với {enemy} leo thang thêm một nhịp; thế đứng hiện tại không còn an toàn và áp lực đè sát lên từng quyết định."
            )

        if game_state.world.discoveries:
            latest = game_state.world.discoveries[-1].content
            return (
                f"Trọng tâm tình huống đã dịch sang manh mối mới: {latest}. Không gian quanh bạn không còn chỉ đe dọa mơ hồ nữa mà đang lộ ra hướng rắc rối cụ thể."
            )

        return game_state.story_state.current_situation

    def _force_objective_progress(self, game_state: GameState) -> str:
        if game_state.world.in_combat:
            return "Giữ nhịp sống sót, đọc đòn của đối thủ và tìm ra một cơ hội kết thúc hoặc thoát giao tranh."
        if game_state.world.discoveries:
            latest = game_state.world.discoveries[-1].content
            return f"Tập trung xác minh ngay manh mối mới nhất: {latest}, trước khi mở thêm nhánh khác."
        return game_state.story_state.current_objective

    def _too_similar(self, left: str | None, right: str | None, threshold: float = 0.84) -> bool:
        a = " ".join(str(left or "").split()).lower().strip()
        b = " ".join(str(right or "").split()).lower().strip()
        if not a or not b:
            return False
        if a == b:
            return True
        return SequenceMatcher(None, a, b).ratio() >= threshold

    def _clear_quest_fields(self, director_output: DirectorOutput) -> None:
        director_output.possible_quest_title = None
        director_output.possible_quest_summary = None
        director_output.possible_quest_objective = None
        director_output.possible_quest_stakes = None

    def _clean_text(self, value: str | None, fallback: str) -> str:
        text = str(value or "").strip()
        return text or fallback

    def _optional_clean(self, value: str | None) -> str | None:
        text = str(value or "").strip()
        return text or None
