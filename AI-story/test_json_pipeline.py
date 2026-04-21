"""
Chạy: python test_json_pipeline.py
Test toàn bộ phần xử lý JSON output của AI:
  - StoryRepairer
  - StoryParser
  - StoryValidator
  - Luồng kết hợp 3 bước (như trong story_pipeline)
"""
import json
import sys

from app.ai.repair.story_repairer import StoryRepairer
from app.ai.parser.story_parser import StoryParser
from app.ai.validators.story_validator import StoryValidator

r = StoryRepairer()
p = StoryParser()
v = StoryValidator()

passed = 0
failed = 0


def check(label, got, expect):
    global passed, failed
    if got == expect:
        print(f"  ✅ {label}")
        passed += 1
    else:
        print(f"  ❌ {label}")
        print(f"     expect = {repr(expect)}")
        print(f"     got    = {repr(got)}")
        failed += 1


def repair_ok(text):
    """Trả True nếu sau khi repair thì parse được JSON hợp lệ."""
    try:
        json.loads(r.repair(text))
        return True
    except Exception:
        return False


# ================================================================
print("\n📦 StoryRepairer — sửa JSON lỗi")
print("─" * 50)

check("Xóa code fence ```json",
      repair_ok('```json\n{"narrative":"ok","choices":["a","b"]}\n```'), True)

check("Xóa code fence ``` thường",
      repair_ok('```\n{"narrative":"ok","choices":["a","b"]}\n```'), True)

check("Đổi single-quote key+value",
      repair_ok("{'narrative': 'xin chào', 'choices': ['a','b']}"), True)

check("Xóa trailing comma trong object",
      repair_ok('{"narrative":"x","choices":["a","b",]}'), True)

check("Xóa trailing comma trong array",
      repair_ok('{"narrative":"x","choices":["a","b",],"new_npcs":[]}'), True)

check("Đóng } còn thiếu",
      repair_ok('{"narrative":"x","choices":["a","b"]'), True)

check("Đóng ] và } còn thiếu",
      repair_ok('{"narrative":"x","choices":["a","b"'), True)

check("Single quote trong array item",
      repair_ok("{'narrative':'x','choices':['lựa chọn 1','lựa chọn 2']}"), True)


# ================================================================
print("\n🔍 StoryParser — đọc JSON từ text AI")
print("─" * 50)

check("Parse JSON thuần",
      p.parse('{"narrative":"test","choices":["a","b"]}').get("narrative"), "test")

check("Parse JSON có code fence",
      p.parse('```json\n{"narrative":"test","choices":["a","b"]}\n```').get("narrative"), "test")

check("Parse text rác → dict rỗng",
      p.parse("AI đang suy nghĩ..."), {})

check("Extract narrative bình thường",
      p.extract_narrative_field_from_text('{"narrative": "trời tối dần", "choices": ["a"]}'),
      "trời tối dần")

check('Extract narrative có dấu " bên trong',
      p.extract_narrative_field_from_text('{"narrative": "cô \\"Linh\\" bước ra", "choices": ["a"]}'),
      'cô "Linh" bước ra')

check("Extract narrative có \\n bên trong",
      p.extract_narrative_field_from_text('{"narrative": "dòng 1\\ndòng 2", "choices": ["a"]}'),
      "dòng 1\ndòng 2")

check("Extract narrative khi không có choices key",
      p.extract_narrative_field_from_text('{"narrative": "chỉ có narrative"}'),
      "chỉ có narrative")

check("Extract narrative từ text rác → rỗng",
      p.extract_narrative_field_from_text("blah blah blah"),
      "")

check("Extract choices bình thường",
      p.extract_choices_field_from_text('{"narrative":"x","choices":["chọn A","chọn B"]}'),
      ["chọn A", "chọn B"])


# ================================================================
print("\n✅ StoryValidator — kiểm tra JSON hợp lệ")
print("─" * 50)

check("Narrative + 2 choices → hợp lệ",
      v.validate_narrative({"narrative": "text", "choices": ["a", "b"]}), True)

check("Narrative + 4 choices → hợp lệ",
      v.validate_narrative({"narrative": "text", "choices": ["a","b","c","d"]}), True)

check("Không có narrative, có 2 choices → hợp lệ",
      v.validate_narrative({"choices": ["a", "b"]}), True)

check("Narrative + chỉ 1 choice → không hợp lệ",
      v.validate_narrative({"narrative": "text", "choices": ["a"]}), False)

check("Narrative + 0 choices → không hợp lệ",
      v.validate_narrative({"narrative": "text", "choices": []}), False)

check("Choices bị trùng nhau → không hợp lệ",
      v.validate_narrative({"narrative": "text", "choices": ["giống nhau", "giống nhau"]}), False)

check("Choices trùng khác hoa thường → không hợp lệ",
      v.validate_narrative({"narrative": "text", "choices": ["Tấn công", "tấn công"]}), False)

check("Choice dài hơn 200 ký tự → không hợp lệ",
      v.validate_narrative({"narrative": "text", "choices": ["a" * 201, "b"]}), False)

check("Cả narrative lẫn choices đều rỗng → không hợp lệ",
      v.validate_narrative({"narrative": "", "choices": []}), False)

check("choices không phải list → không hợp lệ",
      v.validate_narrative({"narrative": "text", "choices": "a,b"}), False)

check("choices dạng dict {choice:...} → hợp lệ",
      v.validate_narrative({"narrative":"text","choices":[{"choice":"a"},{"choice":"b"}]}), True)

check("Director hợp lệ",
      v.validate_director({"current_situation": "đang trong rừng", "current_tension": "cao"}), True)

check("Director dict rỗng → không hợp lệ",
      v.validate_director({}), False)

check("Director tất cả giá trị rỗng → không hợp lệ",
      v.validate_director({"current_situation": "", "current_tension": ""}), False)


# ================================================================
print("\n🔗 Luồng kết hợp — mô phỏng story_pipeline xử lý AI output")
print("─" * 50)

def simulate_pipeline(raw_text: str) -> dict | None:
    """
    Mô phỏng đúng luồng trong story_pipeline.run_narrative():
    1. parse thẳng
    2. repair → parse
    3. extract từng field bằng regex
    Trả dict nếu thành công, None nếu thất bại hoàn toàn.
    """
    # Bước 1
    data = p.parse(raw_text)
    if v.validate_narrative(data):
        return data

    # Bước 2
    repaired = r.repair(raw_text)
    data = p.parse(repaired)
    if v.validate_narrative(data):
        return data

    # Bước 3
    narrative = p.extract_narrative_field_from_text(raw_text).strip()
    choices = p.extract_choices_field_from_text(raw_text)
    if narrative or choices:
        data = {"narrative": narrative, "choices": choices, "new_npcs": [], "quest_hooks": []}
        if v.validate_narrative(data):
            return data

    return None


# Trường hợp 1: AI trả JSON chuẩn
result = simulate_pipeline('{"narrative":"bóng tối bao trùm","choices":["tiến lên","rút lui"]}')
check("Pipeline: JSON chuẩn",
      result is not None and result["narrative"] == "bóng tối bao trùm", True)

# Trường hợp 2: AI trả JSON có code fence
result = simulate_pipeline('```json\n{"narrative":"bước vào hang","choices":["khám phá","quay lại"]}\n```')
check("Pipeline: JSON có code fence",
      result is not None and result["narrative"] == "bước vào hang", True)

# Trường hợp 3: AI trả single quote
result = simulate_pipeline("{'narrative':'gió thổi mạnh','choices':['tiến vào','dừng lại']}")
check("Pipeline: AI dùng single quote",
      result is not None and result["narrative"] == "gió thổi mạnh", True)

# Trường hợp 4: AI trả JSON bị cắt ngang
result = simulate_pipeline('{"narrative":"mưa bắt đầu rơi","choices":["trú mưa","đi tiếp"]')
check("Pipeline: JSON bị cắt ngang (thiếu })",
      result is not None and result["narrative"] == "mưa bắt đầu rơi", True)

# Trường hợp 5: AI trả narrative có dấu " bên trong
result = simulate_pipeline('{"narrative":"lão già tên \\"Minh\\" gật đầu","choices":["hỏi thêm","rời đi"]}')
check('Pipeline: narrative có dấu " bên trong',
      result is not None and '"Minh"' in result["narrative"], True)

# Trường hợp 6: AI chỉ trả 1 choice → validator chặn đúng
result = simulate_pipeline('{"narrative":"text","choices":["chỉ một lựa chọn"]}')
check("Pipeline: chỉ 1 choice → validator chặn",
      result is None, True)

# Trường hợp 7: AI trả text rác hoàn toàn
result = simulate_pipeline("Xin lỗi tôi không thể trả lời câu hỏi này.")
check("Pipeline: text rác hoàn toàn → None",
      result is None, True)


# ================================================================
print(f"\n{'='*50}")
print(f"  KẾT QUẢ: {passed} PASS  |  {failed} FAIL  |  tổng {passed+failed}")
print(f"{'='*50}\n")

sys.exit(0 if failed == 0 else 1)