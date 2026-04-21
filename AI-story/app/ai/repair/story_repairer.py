from __future__ import annotations

import json
import re


class StoryRepairer:
    def repair(self, text: str) -> str:
        fixed = text.strip()

        # Bước 1: xóa code fence ```json ... ``` hoặc ``` ... ```
        fixed = re.sub(r"^```json\s*", "", fixed, flags=re.IGNORECASE)
        fixed = re.sub(r"^```\s*", "", fixed)
        fixed = re.sub(r"\s*```$", "", fixed)
        fixed = fixed.strip()

        # Bước 2: đổi key single-quote thành double-quote  {'key': ...} → {"key": ...}
        fixed = re.sub(r"([{,]\s*)'([^']+?)'\s*:", r'\1"\2":', fixed)

        # Bước 3: đổi value single-quote thành double-quote  : 'value' → : "value"
        fixed = re.sub(
            r":\s*'([^'\n\r]*?)'",
            lambda m: ': ' + json.dumps(m.group(1)),
            fixed,
        )

        # Bước 3b: đổi single-quote còn lại trong array items ['a','b'] → ["a","b"]
        fixed = re.sub(r"'([^'\n\r]*?)'", lambda m: json.dumps(m.group(1)), fixed)

        # Bước 4: thêm dấu đóng } nếu JSON bị cắt ngang (không cân bằng ngoặc)
        fixed = self._close_unclosed_braces(fixed)

        # Bước 5: xóa trailing comma trước } hoặc ]  — lỗi AI hay mắc
        fixed = re.sub(r",\s*([}\]])", r"\1", fixed)

        # Bước 6: escape dấu ngoặc kép nằm trong giá trị string chưa được escape
        fixed = self._escape_unescaped_quotes_in_values(fixed)

        # Bước 7: ép choices về list[str] nếu AI trả choices là list số nguyên
        fixed = self._coerce_choices_to_strings(fixed)

        return fixed.strip()

    # ------------------------------------------------------------------
    # Các hàm helper nội bộ
    # ------------------------------------------------------------------

    def _close_unclosed_braces(self, text: str) -> str:
        """Thêm } hoặc ] còn thiếu vào cuối chuỗi để JSON cân bằng ngoặc."""
        open_count = 0
        open_sq = 0
        in_string = False
        escape_next = False

        for ch in text:
            if escape_next:
                escape_next = False
                continue
            if ch == "\\" and in_string:
                escape_next = True
                continue
            if ch == '"':
                in_string = not in_string
                continue
            if in_string:
                continue
            if ch == "{":
                open_count += 1
            elif ch == "}":
                open_count -= 1
            elif ch == "[":
                open_sq += 1
            elif ch == "]":
                open_sq -= 1

        # Đóng các ngoặc còn mở
        text = text + ("]" * max(open_sq, 0)) + ("}" * max(open_count, 0))
        return text

    def _escape_unescaped_quotes_in_values(self, text: str) -> str:
        """
        Tìm các string value trong JSON và escape dấu " bên trong chưa được escape.
        Ví dụ: "narrative": "cô gái tên "Linh" đứng đó"
             → "narrative": "cô gái tên \"Linh\" đứng đó"
        """
        # Chỉ áp dụng cho các value sau key đã biết
        known_keys = ["narrative", "current_situation", "current_tension",
                      "current_objective", "possible_quest_title",
                      "possible_quest_summary", "possible_quest_objective",
                      "possible_quest_stakes"]

        for key in known_keys:
            pattern = rf'("{key}"\s*:\s*")([^"]*(?:"(?!(?:,|\s*}}|\s*]|\s*"))[^"]*)*?)(")'
            try:
                text = re.sub(pattern, self._fix_value_quotes, text)
            except Exception:
                pass

        return text

    @staticmethod
    def _fix_value_quotes(m: re.Match) -> str:
        prefix = m.group(1)   # "key": "
        value = m.group(2)    # nội dung giữa
        suffix = m.group(3)   # dấu " đóng

        # Escape các dấu " chưa được escape bên trong value
        fixed_value = re.sub(r'(?<!\\)"', '\\"', value)
        return prefix + fixed_value + suffix

    def _coerce_choices_to_strings(self, text: str) -> str:
        """
        Nếu AI trả choices là list số  ["1", 2, 3] hoặc [1, 2, 3]
        thì bỏ qua — để validator và normalize_choices xử lý sau.
        Chỉ cần đảm bảo không crash khi parse.
        Hàm này không thay đổi gì nhưng giữ chỗ để mở rộng sau.
        """
        return text