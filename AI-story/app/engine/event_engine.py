from __future__ import annotations

import random
import uuid

from app.domain.models import GameState, WorldEvent


class EventEngine:
    def generate_events(self, game_state: GameState) -> list[WorldEvent]:
        events: list[WorldEvent] = []

        ws = game_state.world
        world_def = game_state.world_definition
        genre = self._detect_flavor(world_def.genre)

        # 1. Trigger từ danger level
        if ws.danger_level >= 4 and random.random() < 0.5:
            title = self._get_danger_title(genre, ws.danger_level)
            description = self._get_danger_description(
                genre, ws.danger_level, ws.region, ws.landmark
            )

            if not self._is_duplicate_event(game_state, title, "combat"):
                events.append(
                    self._create_event(
                        title=title,
                        description=description,
                        event_type="combat",
                        severity=ws.danger_level,
                        source="danger_level",
                        game_state=game_state,
                    )
                )

        # 2. Trigger từ discovery
        if ws.discoveries:
            last = ws.discoveries[-1]

            if last.type == "danger":
                flag_key = f"discovery_used::{last.content}"
                if not ws.flags.get(flag_key, False) and random.random() < 0.6:
                    title = self._get_discovery_danger_title(genre)
                    if not self._is_duplicate_event(game_state, title, "ambush"):
                        events.append(
                            self._create_event(
                                title=title,
                                description=self._get_discovery_danger_description(
                                    genre, last.content, ws.region, ws.landmark
                                ),
                                event_type="ambush",
                                severity=min(max(ws.danger_level, 3), 5),
                                source="discovery",
                                game_state=game_state,
                                related_discovery=last.content,
                            )
                        )
                    ws.flags[flag_key] = True

            elif last.type == "clue":
                flag_key = f"clue_used::{last.content}"
                if not ws.flags.get(flag_key, False) and random.random() < 0.6:
                    title = self._get_clue_title(genre)
                    if not self._is_duplicate_event(game_state, title, "clue"):
                        events.append(
                            self._create_event(
                                title=title,
                                description=self._get_clue_description(
                                    genre, last.content, ws.region, ws.landmark
                                ),
                                event_type="clue",
                                severity=2,
                                source="discovery",
                                game_state=game_state,
                                related_discovery=last.content,
                            )
                        )
                    ws.flags[flag_key] = True

        return events

    def _get_danger_title(self, genre: str, danger_level: int) -> str:
        danger_titles = {
            "dark_fantasy": ["Lời thì thầm từ tro tàn", "Bóng đen vươn mình", "Ma thuật hoang dã nổi giận"],
            "wasteland": ["Tiếng gầm từ hoang mạc", "Cạm bẫy của kẻ sống sót", "Cơn khát bạo lực"],
            "noir": ["Phát súng trong đêm", "Kẻ săn đêm", "Lời đe dọa vô hình"],
            "mythic_east": ["Linh khí phản phệ", "Trận pháp cổ thức tỉnh", "Yêu quái xuất hiện"],
            "dark_sea": ["Cơn thịnh nộ của biển", "Bóng thuyền ma", "Quái vật từ vực sâu"],
            "spirit": ["Linh hồn oán thức giấc", "Cửa địa ngục hé mở", "Tiếng khóc đêm thanh"],
            "viking": ["Tiếng gầm của Jörmungandr", "Bão tuyết đẫm máu", "Lời nguyền rune"],
        }
        default = ["Nguy cơ cận kề", "Hiểm họa ập đến", "Hơi thở tử thần"]
        titles = danger_titles.get(genre, default)
        if danger_level >= 5:
            return f"{random.choice(titles)} – đỉnh điểm tử vong"
        return random.choice(titles)

    def _get_danger_description(self, genre: str, danger_level: int, region: str, landmark: str) -> str:
        place = " – ".join([x for x in [region, landmark] if x]) or "một khu vực chưa xác định"
        base = f"Tại {place}, không khí bỗng chốc hóa thành lưỡi dao. "
        if genre == "dark_fantasy":
            desc = base + "Những khe nứt dưới đất phun ra khói đen, và từ trong làn khói, một bóng dáng không rõ hình thù lao ra. Mùi máu tanh và lưu huỳnh tràn ngập."
        elif genre == "wasteland":
            desc = base + "Từ đống đổ nát, tiếng động cơ gầm rú vọng ra – một băng cướp trang bị súng ống đang lao tới. Bụi đất mù mịt, và họ không đến để chào hỏi."
        elif genre == "noir":
            desc = base + "Ánh đèn đường cuối cùng tắt phụt. Bạn nghe thấy tiếng giày da trên mặt đường ướt, rồi tiếng chốt an toàn của khẩu súng lục được kéo lên."
        elif genre == "mythic_east":
            desc = base + "Linh khí xoáy thành cơn lốc đen. Trong tâm bão, một con yêu thú với đôi mắt lửa hiện ra. Nó đã đánh hơi thấy người sống."
        elif genre == "dark_sea":
            desc = base + "Mặt nước bỗng sủi bọt. Một xúc tu khổng lồ vươn lên khỏi mặt biển, quật mạnh vào mỏm đá gần bến. Con tàu ma phía xa bắt đầu di chuyển."
        elif genre == "spirit":
            desc = base + "Những chiếc đèn lồng giấy bỗng chuyển sang màu đỏ rực. Từ lòng đất, bàn tay xương trắng bò lên, kéo theo một linh hồn oán đang gào thét."
        elif genre == "viking":
            desc = base + "Băng tuyết nứt toác. Một con sói băng khổng lồ, cao bằng người, lao ra từ hang động, hàm răng lấp lánh như những mũi giáo."
        else:
            desc = base + "Một mối đe dọa bất ngờ hiện ra trước mắt, khiến mọi giác quan của bạn co thắt lại. Nguy hiểm đã đến rất gần."

        if danger_level >= 5:
            desc += " Không còn đường lui. Đây là khoảnh khắc sinh tử."
        return desc

    def _get_discovery_danger_title(self, genre: str) -> str:
        titles = {
            "dark_fantasy": ["Bẫy ma thuật", "Thức tỉnh bóng tối", "Lưỡi hái vô hình"],
            "wasteland": ["Cạm bẫy hoang mạc", "Lãnh địa của kẻ điên", "Tiếng bước chân rình rập"],
            "noir": ["Cú bẫy chết người", "Kẻ phản bội", "Vòng xoáy tội ác"],
            "mythic_east": ["Trận pháp sát nhân", "Yêu khí xông lên", "Lời nguyền phản chủ"],
            "dark_sea": ["Vòng xoáy tử thần", "Tiếng hát của sóng biển", "Cơn bão bất chợt"],
            "spirit": ["Linh hồn phục thù", "Cánh cửa oan nghiệt", "Tiếng gọi từ âm phủ"],
            "viking": ["Băng giá cắn nuốt", "Lưỡi rìu của định mệnh", "Sói đen xuất hiện"],
        }
        default = ["Cạm bẫy ẩn mình", "Mối đe dọa từ dấu vết", "Hiểm họa lộ diện"]
        return random.choice(titles.get(genre, default))

    def _get_discovery_danger_description(self, genre: str, discovery_content: str, region: str, landmark: str) -> str:
        place = " – ".join([x for x in [region, landmark] if x]) or "một khu vực chưa xác định"
        base = f"Từ dấu vết bạn tìm thấy – '{discovery_content}' – một mối nguy bất ngờ ập đến tại {place}. "
        if genre == "dark_fantasy":
            desc = base + "Dòng tro đen bắt đầu chảy thành vòng tròn, và từ trung tâm, một bóng ma phủ áo choàng đen giơ tay về phía bạn. Nó không nói, nhưng bạn nghe thấy tiếng cầu xin trong đầu."
        elif genre == "wasteland":
            desc = base + "Một quả mìn tự chế phát nổ ngay sau lưng. Mảnh văng cào xước mặt đất. Bạn vừa kịp lao vào gốc cây đổ. Phía xa, tiếng cười man dại vọng lại."
        elif genre == "noir":
            desc = base + "Bạn vừa cúi xuống nhặt mảnh giấy thì một viên đạn xẹt qua tai, cắm vào tường gạch. Ai đó đã theo dõi bạn từ khi bạn tìm thấy dấu vết đó."
        elif genre == "mythic_east":
            desc = base + "Những đường phù văn trên mặt đất bỗng sáng rực. Một trận pháp cổ được kích hoạt, hút linh khí xung quanh. Bạn chỉ kịp lùi ra, nhưng một tia sáng đã chạm vào vai."
        elif genre == "dark_sea":
            desc = base + "Một cơn sóng khổng lồ bất ngờ ập vào bến. Nước cuốn theo những mảnh ván nhọn. Bạn bám vào cọc gỗ, nhưng một bàn tay lạnh lẽo kéo chân bạn xuống nước."
        elif genre == "spirit":
            desc = base + "Chiếc lá bùa bạn cầm lên bỗng cháy thành ngọn lửa xanh. Từ trong khói, một khuôn mặt trắng bệch nhìn thẳng vào bạn, miệng mấp máy: 'Trả lại...'"
        elif genre == "viking":
            desc = base + "Mảnh xương khắc rune bạn nhặt được bắt đầu rung lên. Một luồng gió băng giá thổi từ phía bắc, và trên đỉnh đồi xuất hiện bóng dáng một chiến binh đội mũ sừng, tay cầm rìu."
        else:
            desc = base + "Những gì tưởng chừng vô hại bỗng trở thành mồi lửa cho thảm họa. Bạn chỉ kịp nhận ra mình đã vô tình giẫm phải cạm bẫy."
        return desc

    def _get_clue_title(self, genre: str) -> str:
        titles = {
            "dark_fantasy": ["Bí ẩn tro tàn", "Lời thì thầm từ quá khứ", "Mảnh vỡ của số phận"],
            "wasteland": ["Đường đến nơi trú ẩn", "Mật mã sinh tồn", "Nhật ký của người chết"],
            "noir": ["Chìa khóa bí mật", "Lời khai cuối cùng", "Bức ảnh không người"],
            "mythic_east": ["Thiên cơ lộ diện", "Phù văn thất truyền", "Dấu ấn nhân quả"],
            "dark_sea": ["Hải đồ cổ", "Lời tiên tri trên sóng", "Kho báu chìm sâu"],
            "spirit": ["Cánh cửa vô hình", "Bài hát siêu thoát", "Vật dẫn linh hồn"],
            "viking": ["Rune của thần", "Đường đến Valhalla", "Lời nguyền của vua băng"],
        }
        default = ["Manh mối mới", "Dấu vết quan trọng", "Bí ẩn hé lộ"]
        return random.choice(titles.get(genre, default))

    def _get_clue_description(self, genre: str, discovery_content: str, region: str, landmark: str) -> str:
        place = " – ".join([x for x in [region, landmark] if x]) or "một khu vực chưa xác định"
        base = f"Từ {discovery_content} tại {place}, bạn tìm thấy một đầu mối mới. "
        if genre == "dark_fantasy":
            desc = base + "Trên mảnh đá vỡ, những dòng chữ cổ hiện ra dưới ánh lửa: 'Ai muốn sống, đừng bao giờ vào hầm mộ phía tây bắc. Kẻ canh giữ không ngủ.'"
        elif genre == "wasteland":
            desc = base + "Một tấm bản đồ cũ, ghi rõ vị trí kho nước ngầm và lối thoát khỏi vùng chết. Nhưng bản đồ có dòng chú thích bằng máu: 'Họ đã ở đó trước chúng ta.'"
        elif genre == "noir":
            desc = base + "Một cuộn băng ghi âm giấu dưới tấm ván lỏng. Bạn bật lên và nghe thấy giọng nói thì thầm: 'Sự thật ở phòng 303, khách sạn Regret. Hãy đến trước bình minh.'"
        elif genre == "mythic_east":
            desc = base + "Một viên ngọc nhỏ còn vương linh khí. Kề vào tai, bạn nghe thấy tiếng của một đạo sĩ già: 'Phong ấn phía nam đã yếu. Tìm kiếm thanh kiếm Long Uyên.'"
        elif genre == "dark_sea":
            desc = base + "Một chiếc chai thủy tinh, bên trong cuộn giấy viết bằng mực phát quang: 'Hòn đảo của người chết chỉ lộ ra vào lúc thủy triều xuống thấp nhất, khi mặt trăng che khuất sao Bắc Cực.'"
        elif genre == "spirit":
            desc = base + "Một chiếc lược gỗ rơi dưới gốc đa. Trên lược khắc tên một cô gái. Khi bạn cầm lên, bóng dáng cô ấy hiện ra trong vũng nước, chỉ tay về phía ngôi miếu đổ."
        elif genre == "viking":
            desc = base + "Một mảnh rune nhỏ, khi ghép vào tảng đá chính, nó phát sáng và vẽ ra một con đường dẫn về phía bắc, nơi có 'Lăng mộ của vua băng'."
        else:
            desc = base + "Bạn nhặt lên một vật nhỏ, và bỗng nhiên những mảnh ghép ký ức hoặc dữ kiện bắt đầu kết nối với nhau. Một bức tranh lớn dần hiện ra."
        return desc

    def _create_event(
        self,
        title: str,
        description: str,
        event_type: str,
        severity: int,
        source: str,
        game_state: GameState,
        related_discovery: str = "",
    ) -> WorldEvent:
        ws = game_state.world
        return WorldEvent(
            event_id=str(uuid.uuid4()),
            title=title,
            description=description,
            event_type=event_type,
            severity=severity,
            trigger_source=source,
            related_discovery=related_discovery,
            related_region=ws.region,
            related_landmark=ws.landmark,
        )

    def _is_duplicate_event(self, game_state: GameState, title: str, event_type: str) -> bool:
        recent_events = (game_state.active_events or [])[-3:]
        return any(
            e.title == title and e.event_type == event_type and not e.is_resolved
            for e in recent_events
        )

    def _detect_flavor(self, genre: str) -> str:
        g = (genre or "").lower()

        if "dark fantasy" in g:
            return "dark_fantasy"
        if "post-apocalyptic" in g:
            return "wasteland"
        if "noir" in g or "cyberpunk" in g:
            return "noir"
        if "wuxia" in g or "tiên hiệp" in g:
            return "mythic_east"
        if "hải trình" in g or "nautical" in g:
            return "dark_sea"
        if "spirit" in g or "yokai" in g:
            return "spirit"
        if "viking" in g or "norse" in g:
            return "viking"

        return "default"
