from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

MIN_CHOICES = 2       # game cần ít nhất 2 lựa chọn để người chơi có thể chọn
MAX_CHOICES = 4       # giới hạn tối đa theo prompt
MAX_CHOICE_LEN = 200  # 1 choice không nên dài hơn 200 ký tự


class StoryValidator:
    def validate_narrative(self, data: dict) -> bool:
        if not isinstance(data, dict):
            logger.debug("validate_narrative FAIL: data không phải dict")
            return False

        narrative = data.get("narrative")
        choices = data.get("choices", [])

        # narrative phải là string nếu có
        if narrative is not None and not isinstance(narrative, str):
            logger.debug("validate_narrative FAIL: narrative không phải str")
            return False

        # choices phải là list
        if not isinstance(choices, list):
            logger.debug("validate_narrative FAIL: choices không phải list")
            return False

        # Phải có ít nhất narrative hoặc choices
        has_narrative = bool(str(narrative or "").strip())
        if not has_narrative and len(choices) == 0:
            logger.debug("validate_narrative FAIL: cả narrative lẫn choices đều rỗng")
            return False

        # Nếu có narrative, phải có đủ choices để người chơi chọn
        if has_narrative and len(choices) < MIN_CHOICES:
            logger.debug(
                "validate_narrative FAIL: có narrative nhưng chỉ có %d choices (cần >= %d)",
                len(choices), MIN_CHOICES,
            )
            return False

        # Kiểm tra từng choice
        seen: set[str] = set()
        for choice in choices:
            if isinstance(choice, str):
                text = choice.strip()
                if not text:
                    logger.debug("validate_narrative FAIL: choice rỗng")
                    return False
                if len(text) > MAX_CHOICE_LEN:
                    logger.debug("validate_narrative FAIL: choice quá dài (%d ký tự)", len(text))
                    return False
                key = text.lower()
                if key in seen:
                    logger.debug("validate_narrative FAIL: choice bị trùng: %s", text[:40])
                    return False
                seen.add(key)

            elif isinstance(choice, dict):
                value = choice.get("choice") or choice.get("text")
                if not value:
                    logger.debug("validate_narrative FAIL: choice dict thiếu key 'choice'/'text'")
                    return False
            else:
                logger.debug("validate_narrative FAIL: choice có kiểu lạ: %s", type(choice))
                return False

        return True

    def validate_director(self, data: dict) -> bool:
        if not isinstance(data, dict):
            logger.debug("validate_director FAIL: data không phải dict")
            return False

        meaningful_keys = [
            "current_situation",
            "current_tension",
            "current_objective",
            "unresolved_questions",
        ]
        result = any(k in data and data[k] for k in meaningful_keys)
        if not result:
            logger.debug("validate_director FAIL: không có key có giá trị nào trong %s", meaningful_keys)
        return result