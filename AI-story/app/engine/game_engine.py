from __future__ import annotations

from typing import List

from app.domain.enums import ActionType
from app.domain.models import GameState, PlayerAction, Discovery
from app.engine.rules import advance_time, mark_flag

import random

class GameEngine:
    def apply_action(self, game_state: GameState, action: PlayerAction) -> List[str]:
        state_changes: List[str] = []

        if action.action_type == ActionType.EXPLORE.value:
            self._handle_explore(game_state, action, state_changes)

        elif action.action_type == ActionType.TALK.value:
            self._handle_talk(game_state, action, state_changes)

        elif action.action_type == ActionType.TAKE_ITEM.value:
            self._handle_take_item(game_state, action, state_changes)

        elif action.action_type == ActionType.USE_ITEM.value:
            self._handle_use_item(game_state, action, state_changes)

        elif action.action_type == ActionType.ATTACK.value:
            self._handle_attack(game_state, action, state_changes)

        previous_time = game_state.world.time_of_day
        game_state.world.time_of_day = advance_time(game_state.world.time_of_day)
        game_state.story_state.current_time_context = game_state.world.time_of_day
        game_state.turn_count += 1

        state_changes.append(f"Turn tăng lên {game_state.turn_count}.")
        state_changes.append(
            f"Thời gian chuyển từ {previous_time} sang {game_state.world.time_of_day}."
        )
        state_changes.append(f"Vị trí hiện tại: {game_state.world.location}.")

        return state_changes

    def _handle_talk(
        self,
        game_state: GameState,
        action: PlayerAction,
        state_changes: List[str],
    ) -> None:
        mark_flag(game_state, "talked_to_npc", True)
        state_changes.append(f"Nhân vật chính đã trò chuyện: {action.content}.")

    def _handle_take_item(
        self,
        game_state: GameState,
        action: PlayerAction,
        state_changes: List[str],
    ) -> None:
        state_changes.append(f"Nhân vật chính thử lấy vật phẩm: {action.content}.")
        mark_flag(game_state, "attempted_take_item", True)

    def _handle_use_item(
        self,
        game_state: GameState,
        action: PlayerAction,
        state_changes: List[str],
    ) -> None:
        state_changes.append(f"Nhân vật chính thử dùng vật phẩm: {action.content}.")
        mark_flag(game_state, "used_item", True)

    def _handle_attack(
        self,
        game_state: GameState,
        action: PlayerAction,
        state_changes: List[str],
    ) -> None:
        state_changes.append(f"Nhân vật chính thực hiện hành động tấn công: {action.content}.")
        mark_flag(game_state, "combat_triggered", True)

    def _handle_explore(
    self,
    game_state: GameState,
    action: PlayerAction,
    state_changes: List[str],
) -> None:
        world = game_state.world_definition
        ws = game_state.world

        old_region = ws.region
        old_landmark = ws.landmark

        # Tăng danger nhẹ mỗi lần explore
        ws.danger_level = min(ws.danger_level + 1, 5)

        # Đổi region theo world nếu có notable_regions
        if world.notable_regions:
            if random.random() < 0.4:  # chỉ 40% đổi vùng
                candidate_regions = [r for r in world.notable_regions if r != ws.region]
                if candidate_regions:
                    ws.region = random.choice(candidate_regions)

        # Pool landmark nâng cấp (giàu chất mô tả hơn)
        landmark_pool = [
            "một cấu trúc đổ nát đầy vết rỉ sét",
            "dấu vết kỳ lạ in sâu trên mặt đất",
            "khu vực có dấu hiệu hoạt động rất gần đây – gần như ngay trước khi bạn đến",
            "một điểm bất thường trong môi trường: nhiệt độ, ánh sáng hay trọng lực dường như bị bẻ cong",
        ]

        genre = world.genre.lower()

        if "dark fantasy" in genre:
            landmark_pool += [
                "tàn tích ma thuật với những vòng tròn gọi triệu cũ kỹ",
                "bàn thờ bị nguyền rủa, mặt đá phủ đầy vết máu đen khô",
                "tháp gãy phủ tro, từng tầng sụp đổ như một bộ xương khổng lồ",
                "lối vào hầm ngầm tối om, có mùi khét của ma thuật hoang dã",
                "khu vườn đá điêu tàn với những bức tượng nhìn về hướng tây bắc – không ai biết vì sao",
            ]
        elif "post-apocalyptic" in genre or "viễn tây hoang tàn" in genre:
            landmark_pool += [
                "xe tải bỏ hoang, lốp mủn, cửa bung ra, bên trong có thứ gì đó đã từng sống",
                "khu trú ẩn dưới lòng đất với cửa sắt hàn kín – có tiếng gõ từ bên trong?",
                "trạm tiếp tế cũ, két sắt bị phá, trên tường viết bằng máu: 'ĐỪNG VÀO'",
                "cây cầu gãy bắc qua khe nứt, nơi người ta kể rằng bóng người hay xuất hiện lúc chạng vạng",
                "một chiếc máy bay rơi, mọc rêu và dây leo, cánh quạt còn xoay nhẹ trong gió",
            ]
        elif "noir" in genre or "cyberpunk" in genre:
            landmark_pool += [
                "con hẻm tối không đèn, mỗi bước chân vọng ra như tiếng gõ cửa địa ngục",
                "tòa nhà bị giám sát bởi những camera đỏ lập lòe – có ai đó đang xem",
                "quán bar mờ ám, cửa kính mờ đục, bên trong thoáng tiếng đàn và tiếng cười khanh khách",
                "mái nhà cao tầng, nơi những chiếc ăng-ten chụm vào nhau như đang thì thầm",
                "trạm điện cũ, dây trần vẫn phát ra tiếng vo ve, và một chiếc ghế gỗ ở giữa phòng",
            ]
        elif "tiên hiệp" in genre or "wuxia" in genre or "mythic eastern fantasy" in genre:
            landmark_pool += [
                "miếu cổ với mái ngói rêu phong, bên trong một bức tượng không đầu vẫn còn linh khí quẩn quanh",
                "trận pháp cũ khắc trên nền đá, những đường nét phù văn mờ dần nhưng vẫn phát ra năng lượng nhẹ",
                "bia đá khắc phù văn, mặt bia có một dòng chữ: 'Kẻ đến đây phải trả một điều ước bằng một nỗi nhớ'",
                "gốc cây cổ thụ, rễ cây quấn quanh một thanh kiếm gỉ, ai đó đã từng cắm ở đây cả trăm năm",
                "suối nước trong vắt, nhưng nước chảy ngược từ dưới lên – dấu hiệu của đất mạch đảo ngược",
            ]
        elif "hải trình" in genre or "nautical" in genre:
            landmark_pool += [
                "bến cập tạm, nơi những chiếc thuyền đánh cá cũ nằm nghiêng, lưới rách giăng mắc",
                "xác tàu dạt vào bờ, mạn thủng, trên cột buồm còn vắt vẻo một chiếc giày da",
                "mỏm đá có ký hiệu hàng hải lạ – hình xoắn ốc và con mắt – mà chẳng ai dám giải mã",
                "ngọn hải đăng bỏ hoang, đèn không còn sáng, nhưng thỉnh thoảng vẫn quay như một cái máy ma",
                "vũng nước tĩnh lặng giữa biển, mặt nước phản chiếu bầu trời nhưng không có bóng của bạn",
            ]
        elif "spirit" in genre or "yokai" in genre:
            landmark_pool += [
                "cổng torii cũ, sơn đỏ bong tróc, nhưng khi bước qua, bạn cảm thấy mình nhẹ hơn một chút",
                "đèn lồng giấy treo lơ lửng trên không trung, không dây, không trụ, chỉ có ánh sáng xanh lạnh",
                "vòng đá nghi lễ, những hòn đá xếp thành vòng tròn, ở giữa là một bát nước không bao giờ cạn",
                "cây tế lễ, nơi những dải vải trắng bay trong gió, mỗi dải là một linh hồn chưa siêu thoát",
                "chiếc cầu gỗ cong vồng, bắc qua một dòng sông khô cạn – khi bạn lên cầu, bạn nghe thấy tiếng khóc dưới gầm",
            ]
        elif "viking" in genre or "norse" in genre:
            landmark_pool += [
                "cột đá rune nứt vỡ, những ký tự cổ phát sáng mỗi khi trời tối, kể câu chuyện về trận chiến cuối cùng của một vua",
                "hang băng cổ, sâu hun hút, bên trong vọng ra tiếng gầm của sinh vật bị nhốt từ kỷ băng hà",
                "đài hiến tế phủ tuyết, trên bệ đá còn vết máu đã đông cứng hàng thế kỷ",
                "con thuyền dài đóng băng giữa thảo nguyên, mái chèo dựng đứng như những ngôi mộ",
                "đỉnh núi có hình đầu đại bàng, nơi người ta đồn rằng thần Odin từng đậu xuống",
            ]

        if ws.danger_level >= 4:
            new_landmark = random.choice(landmark_pool[-3:])  # mấy cái nguy hiểm hơn
        else:
            new_landmark = random.choice(landmark_pool)
        ws.landmark = new_landmark

        # Pool discovery nâng cấp
        discovery_pool = [
            f"dấu vết liên quan tới {action.content} – một manh mối nhỏ nhưng có thể là chìa khóa",
            "dấu chân lạ, không rõ người hay thú, mới đến nỗi đất còn chưa kịp khô",
            "vết máu cũ, đã khô và thâm đen, nhưng xung quanh không có xác chết hay dấu hiệu ẩu đả",
            "âm thanh bất thường – tiếng khóc, tiếng cười, hay tiếng kim loại cọ vào nhau – vọng từ đâu đó",
            "mùi lạ trong không khí: khét, tanh, hoặc hương trầm rất nồng, như thể vừa có nghi lễ gần đây",
        ]

        if "dark fantasy" in genre:
            discovery_pool += [
                "tro đen còn ấm – ai đó đã đốt lửa chỉ vài giờ trước, nhưng không để lại dấu chân",
                "dấu hiệu ma thuật rò rỉ: những vệt sáng xanh nhạt bò trên mặt đất như mạch nước ngầm",
                "một chiếc răng nanh khổng lồ cắm trên cây, máu vẫn chảy nhỏ giọt xuống đất",
                "mảnh giấy da ghi một lời nguyền, chưa đọc hết đã thấy đầu ngón tay tê cứng",
            ]
        elif "post-apocalyptic" in genre or "viễn tây hoang tàn" in genre:
            discovery_pool += [
                "vỏ đạn cũ, vẫn còn mùi thuốc súng – cuộc đấu súng diễn ra không lâu trước khi bạn đến",
                "dấu bánh xe mờ trên đất khô, kéo dài về phía chân trời, nơi có làn khói mờ ảo",
                "bình nước còn một nửa, bên cạnh là ba viên đạn và một bức ảnh chụp gia đình – mặt đã bị cào xước",
                "sợi dây thừng thắt nút, từng nút là một ngày sống sót, nhưng dây đã đứt ở nút thứ bảy",
            ]
        elif "noir" in genre or "cyberpunk" in genre:
            discovery_pool += [
                "mẩu giấy ghi mật mã, chỉ vỏn vẹn bốn con số: 0-8-1-2, kèm một cái tên 'Red Hook'",
                "camera quay lén giấu kín trong bảng quảng cáo cũ, đèn đỏ vẫn nhấp nháy – nó đang ghi hình",
                "chiếc mũ phớt rơi dưới cống, bên trong có một viên đạn và một tờ đô la nhuộm máu",
                "điếu thuốc còn cháy dở trên bậu cửa sổ, người hút vừa rời đi khi bạn xuất hiện",
            ]
        elif "tiên hiệp" in genre or "wuxia" in genre or "mythic eastern fantasy" in genre:
            discovery_pool += [
                "tàn dư linh khí – những hạt sáng lấp lánh như phù sa, tan biến khi bạn chạm vào",
                "mảnh bùa cũ cháy dở, nét chữ vẫn còn đọc được: 'Phong... sơn...'",
                "một giọt máu tươi trên phiến đá, nhưng không thấy ai bị thương, và máu bốc hơi thành sương đỏ",
                "tiếng kiếm khách vọng từ xa, nhưng khi bạn nín thở lắng nghe, chỉ còn gió",
            ]
        elif "hải trình" in genre or "nautical" in genre:
            discovery_pool += [
                "mảnh gỗ tàu mục, khắc dòng chữ 'Gledeligt Rejse' - 'Hành trình hạnh phúc' trong tiếng cổ",
                "tiếng còi tàu vọng xa, ba hồi dài, một hồi ngắn - tín hiệu cầu cứu của một thủy thủ đoàn đã mất",
                "chiếc chai thủy tinh trôi dạt, bên trong cuộn giấy viết: 'Ai mở ra sẽ thừa kế lời nguyền của thuyền trưởng'",
                "một chiếc mỏ neo bám đầy hàu, kéo lê trên cát - dường như tự nó di chuyển",
            ]
        elif "spirit" in genre or "yokai" in genre:
            discovery_pool += [
                "lá bùa rách, viết bằng mực đỏ, nhưng chữ trên bùa không phải tiếng người",
                "hơi lạnh bất thường giữa không khí ấm, như có bàn tay vô hình vừa chạm vào gáy bạn",
                "một bông hoa nở giữa mùa đông, cánh hoa trắng muốt, khi ngắt xuống thì biến thành giấy",
                "tiếng trẻ con cười khúc khích trong bụi tre, nhưng chỉ có những chiếc bóng nhỏ thoắt ẩn thoắt hiện",
            ]
        elif "viking" in genre or "norse" in genre:
            discovery_pool += [
                "dấu cào trên băng - ba móng, rộng bằng bàn tay, kéo dài thành vệt - sinh vật rất lớn vừa qua",
                "mảnh xương khắc rune, có lẽ từ một chiến binh, rune báo trước một trận bão tuyết sắp đến",
                "chiếc búa đá gãy cán, nhưng khi cầm lên, bạn thấy nặng hơn cả thép",
                "một cọc gỗ cắm trên đỉnh đồi, trên đỉnh cọc là đầu lâu ngựa quay về hướng bắc - lời cảnh báo",
            ]

        discovery_text = random.choice(discovery_pool)
        danger_keywords = ["máu", "cào", "gầm", "lời nguyền", "bị nhốt"]

        dtype = "danger" if any(k in discovery_text for k in danger_keywords) else "clue"
        if random.random() < 0.7:
            if not any(d.content == discovery_text for d in ws.discoveries):
                ws.discoveries.append(
                    Discovery(
                        content=discovery_text,
                        type=dtype
                    )
                )

        ws.discoveries = ws.discoveries[-6:]

        # === SYNC STATE (QUAN TRỌNG) ===
        ws.refresh_location()
        ws.refresh_threat_state()

        # === STATE CHANGES ===
        old_loc = f"{old_region or 'khu vực chưa xác định'} - {old_landmark or 'điểm chưa xác định'}"

        state_changes.append(
            f"Nhân vật chính rời khỏi {old_loc} và tiến sâu hơn vào {ws.full_location}."
        )
        state_changes.append(
            f"Mức độ nguy hiểm hiện tại: {ws.danger_level}/5 ({ws.threat_state})."
        )

        if ws.discoveries:
            state_changes.append(
                f"Phát hiện gần nhất: {ws.discoveries[-1].content}"
            )

        if ws.danger_level >= 4:
            state_changes.append(
                "Không khí trở nên cực kỳ nguy hiểm. Một biến cố lớn có thể xảy ra bất cứ lúc nào."
            )

        mark_flag(game_state, "explored_area", True)
        mark_flag(game_state, f"explored_{game_state.turn_count}", True)