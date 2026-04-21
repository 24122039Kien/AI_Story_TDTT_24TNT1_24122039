from __future__ import annotations

import json
import re


class StoryParser:
    def parse(self, text: str) -> dict:
        cleaned = self._strip_code_fence(text)

        data = self._try_json(cleaned)
        if isinstance(data, dict):
            return data

        block = self._extract_json_block(cleaned)
        if block:
            data = self._try_json(block)
            if isinstance(data, dict):
                return data

        return {}

    def extract_narrative_payload_from_text(self, text: str) -> dict:
        narrative = self.extract_narrative_field_from_text(text)
        choices = self.extract_choices_field_from_text(text)

        return {
            "narrative": narrative,
            "choices": choices,
            "new_npcs": [],
            "quest_hooks": [],
        }

    def extract_narrative_field_from_text(self, text: str) -> str:
        # Cách 1: dùng json.JSONDecoder để tìm chính xác boundary của string value.
        # Đây là cách chính xác nhất — xử lý đúng mọi escaped char như \" \n \t
        result = self._extract_string_value_by_key(text, "narrative")
        if result:
            return result.strip()

        # Cách 2 (fallback): regex nhận diện escaped quote \" bên trong value
        # Pattern khớp cả trường hợp narrative có dấu \" bên trong
        match = re.search(
            r'"narrative"\s*:\s*"((?:[^"\\]|\\.)*)"',
            text,
            re.DOTALL,
        )
        if match:
            return self._decode_json_string(match.group(1)).strip()

        # Cách 3: single-quote fallback cho trường hợp AI dùng dấu nháy đơn
        match = re.search(r"'narrative'\s*:\s*'([\s\S]*?)'\s*,\s*'choices'", text)
        if match:
            return match.group(1).strip()

        return ""

    def extract_choices_field_from_text(self, text: str) -> list[str]:
        match = re.search(r'"choices"\s*:\s*(\[[\s\S]*?\])', text)
        if match:
            parsed = self._try_json(match.group(1))
            if isinstance(parsed, list):
                return self._normalize_choices(parsed)

        match = re.search(r"'choices'\s*:\s*(\[[\s\S]*?\])", text)
        if match:
            repaired = self._repair_array_pseudo_json(match.group(1))
            parsed = self._try_json(repaired)
            if isinstance(parsed, list):
                return self._normalize_choices(parsed)

        return []

    # ------------------------------------------------------------------
    # Helpers nội bộ
    # ------------------------------------------------------------------

    def _extract_string_value_by_key(self, text: str, key: str) -> str:
        """
        Tìm vị trí của key trong text rồi dùng json.JSONDecoder.raw_decode()
        để decode chính xác phần string value kể từ dấu " mở đầu.
        Xử lý đúng mọi escaped character bên trong value (\\", \\n, \\t, ...).
        """
        pattern = rf'"{re.escape(key)}"\s*:\s*"'
        m = re.search(pattern, text)
        if not m:
            return ""

        # Lấy vị trí của dấu " mở đầu value (ký tự cuối của match)
        value_start = m.end() - 1
        decoder = json.JSONDecoder()
        try:
            value, _ = decoder.raw_decode(text, value_start)
            if isinstance(value, str):
                return value
        except Exception:
            pass
        return ""

    def _try_json(self, text: str):
        try:
            return json.loads(text)
        except Exception:
            return None

    def _strip_code_fence(self, text: str) -> str:
        text = text.strip()
        text = re.sub(r"^```json\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"^```\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
        return text.strip()

    def _extract_json_block(self, text: str) -> str | None:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            return text[start:end + 1]
        return None

    def _decode_json_string(self, value: str) -> str:
        try:
            return json.loads(f'"{value}"')
        except Exception:
            return value

    def _repair_array_pseudo_json(self, text: str) -> str:
        fixed = text
        fixed = re.sub(r"([{,]\s*)'([^']+?)'\s*:", r'\1"\2":', fixed)
        fixed = re.sub(
            r':\s*\'([^\'\n\r]*?)\'',
            lambda m: ': ' + json.dumps(m.group(1)),
            fixed,
        )
        fixed = re.sub(r"'([^'\n\r]*?)'", lambda m: json.dumps(m.group(1)), fixed)
        return fixed

    def _normalize_choices(self, choices) -> list[str]:
        normalized: list[str] = []

        if not isinstance(choices, list):
            return normalized

        for item in choices[:4]:
            if isinstance(item, str):
                text = item.strip()
                if text:
                    normalized.append(text)
            elif isinstance(item, dict):
                value = item.get("choice") or item.get("text")
                if value:
                    normalized.append(str(value).strip())

        return normalized