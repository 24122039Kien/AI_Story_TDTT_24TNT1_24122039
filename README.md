# JSON Output Pipeline — Fix & Improvement

## Tổng quan

Phần này mô tả những vấn đề đã được phát hiện và fix trong hệ thống xử lý JSON output từ AI, bao gồm 3 file chính và 1 file điều phối.

---

## Các file liên quan

| File | Vai trò |
|---|---|
| `app/ai/repair/story_repairer.py` | Sửa JSON bị lỗi cú pháp trước khi parse |
| `app/ai/parser/story_parser.py` | Đọc và extract dữ liệu từ text AI trả về |
| `app/ai/validators/story_validator.py` | Kiểm tra JSON đã hợp lệ theo yêu cầu game chưa |
| `app/services/story_pipeline.py` | Điều phối toàn bộ luồng: gọi AI → parse → validate → fallback |

---

## Vấn đề & Fix chi tiết

### 1. `story_repairer.py` — Repair quá ít trường hợp

**Vấn đề:**
File gốc chỉ xử lý được 2 trường hợp: xóa code fence ` ```json ``` ` và đổi single-quote key/value thành double-quote. Nhưng AI thực tế còn sinh ra nhiều dạng lỗi khác khiến JSON không parse được:

```
# Các lỗi KHÔNG được xử lý trước khi fix:
{"narrative": "text", "choices": ["a", "b",]}   ← trailing comma
{"narrative": "x", "choices": ["a", "b"]         ← thiếu dấu đóng }
{'narrative': 'x', 'choices': ['a', 'b']}        ← single quote trong array item
```

**Fix — tăng từ 3 bước lên 7 bước:**

| Bước | Xử lý |
|---|---|
| 1 | Xóa code fence ` ```json ``` ` hoặc ` ``` ` |
| 2 | Đổi single-quote key → double-quote `{'key':` → `{"key":` |
| 3 | Đổi single-quote value → double-quote `: 'val'` → `": "val"` |
| **3b** *(mới)* | Đổi single-quote còn lại trong array item `['a','b']` → `["a","b"]` |
| **4** *(mới)* | Đóng `}` / `]` còn thiếu khi JSON bị cắt ngang |
| **5** *(mới)* | Xóa trailing comma trước `}` hoặc `]` |
| **6** *(mới)* | Escape dấu `"` chưa được escape bên trong string value |

---

### 2. `story_parser.py` — Regex cắt ngang narrative chứa dấu `"`

**Vấn đề:**
Hàm `extract_narrative_field_from_text()` dùng regex với pattern `[\s\S]*?` (non-greedy). Pattern này dừng lại ở dấu `"` **đầu tiên** gặp phải, nên nếu narrative có dấu ngoặc kép bên trong thì bị cắt ngang:

```python
# Regex cũ bị cắt ở đây:
{"narrative": "lão già tên "Minh" gật đầu", "choices": [...]}
#                            ↑ dừng ở đây → lấy sai
```

**Fix:**
Thay regex cũ bằng `json.JSONDecoder.raw_decode()` — đây là cách chính xác nhất, đọc đúng boundary của string kể cả khi có ký tự đặc biệt bên trong. Giữ regex cũ làm fallback dự phòng, thêm fallback thứ 3 cho trường hợp single-quote.

```
Luồng extract narrative mới:
  1. json.JSONDecoder.raw_decode()  ← chính xác nhất, xử lý \" \n \t đúng
  2. Regex với pattern ((?:[^"\\]|\\.)*)  ← fallback, nhận diện escaped char
  3. Single-quote regex  ← fallback cuối cho trường hợp AI dùng nháy đơn
```

---

### 3. `story_validator.py` — Kiểm tra chưa đủ chặt

**Vấn đề:**
Validator gốc không kiểm tra một số trường hợp quan trọng với game:

- Có narrative nhưng chỉ có 1 choice (hoặc 0 choice) → vẫn pass, người chơi không có gì để chọn
- Choices bị trùng nội dung → người chơi thấy 2 lựa chọn giống hệt nhau
- Choice dài vô hạn → UI hiển thị bị vỡ
- Khi fail không có log → rất khó debug production

**Fix — thêm 4 rule mới:**

| Rule | Mô tả |
|---|---|
| `MIN_CHOICES = 2` | Nếu có narrative thì phải có ít nhất 2 choices |
| `MAX_CHOICE_LEN = 200` | Mỗi choice tối đa 200 ký tự |
| Duplicate check | Phát hiện choices trùng nhau (so sánh case-insensitive) |
| Logging | Thêm `logger.debug()` ở từng điểm fail để dễ trace |

---

### 4. `story_pipeline.py` — `run_director()` không có repair fallback

**Vấn đề:**
`run_narrative()` có 4 tầng xử lý khi JSON lỗi. Nhưng `run_director()` chỉ có 1 tầng — nếu validate fail thì lặng lẽ dùng lại state cũ, không thử repair, không có log.

**Fix:**
Thêm bước repair + parse lại trước khi bỏ cuộc, tương tự `run_narrative()`:

```python
# Trước:
if not self.validator.validate_director(data):
    data = {}  # bỏ cuộc luôn, không thử gì thêm

# Sau:
if not self.validator.validate_director(data):
    repaired = self.repairer.repair(raw_text)   # thử repair
    data = self.parser.parse(repaired)          # thử parse lại

if not self.validator.validate_director(data):
    self._debug_pipeline("DIRECTOR INVALID → dùng state cũ", None)
    data = {}  # mới bỏ cuộc, và có log rõ ràng
```

---

### 5. `story_pipeline.py` — `_safe_json()` không có log và crash khi fallback AI lỗi

**Vấn đề:**
- Nếu `fallback_provider = None` (chưa cấu hình): bỏ qua hoàn toàn không có log → không biết tại sao pipeline fail
- Nếu fallback AI ném exception: toàn bộ request crash theo vì không có try/except

**Fix:**
- Bọc fallback AI trong `try/except Exception`
- Thêm log rõ lý do từng bước thất bại

```python
# Trước: không có try/except, không có log
repaired = self.fallback_provider.generate(...).text

# Sau:
try:
    repaired = self.fallback_provider.generate(...).text
    ...
except Exception as e:
    self._debug_pipeline("_safe_json: fallback AI lỗi exception", str(e))

# Thêm log khi fallback_provider chưa cấu hình:
elif use_fallback and self.fallback_provider is None:
    self._debug_pipeline("_safe_json: fallback_provider chưa cấu hình — bỏ qua", None)
```

---

## Luồng xử lý sau khi fix

```
AI trả raw text
    │
    ▼
[1] parser.parse()  ──────────────────────────────────→ OK: dùng ngay
    │ fail
    ▼
[2] repairer.repair() → parser.parse() ───────────────→ OK: dùng ngay
    │ fail
    ▼
[3] validator.validate_narrative()
    │ fail
    ▼
[4] regex extract từng field (narrative + choices) ───→ OK: dùng ngay
    │ fail
    ▼
[5] _build_narrative_fallback()  ← hardcode tiếng Việt dựa trên game state
```

---

## Test

File test standalone (không cần import từ `app`, chạy được ở bất kỳ đâu):

```bash
python test_json_pipeline_standalone.py
```

**Kết quả mong đợi:**
```
[StoryRepairer]    8/8  OK
[StoryParser]      9/9  OK
[StoryValidator]  14/14 OK
[Luong ket hop]    7/7  OK

KET QUA: 38 PASS  |  0 FAIL  |  tong 38
```

**Các trường hợp được test:**

| Nhóm | Trường hợp |
|---|---|
| Repairer | Code fence, single-quote, trailing comma, thiếu `}`, thiếu `]` |
| Parser | JSON thuần, có code fence, text rác, narrative có `"` bên trong, có `\n` |
| Validator | Min choices, max length, duplicate, dict format, director |
| Pipeline | JSON chuẩn, code fence, single-quote, bị cắt ngang, có `"` bên trong, 1 choice bị chặn, text rác |

---

## Ghi chú kỹ thuật

- Python yêu cầu: **3.10+** (dùng `str | None` type hint)
- Không thêm dependency mới — chỉ dùng thư viện chuẩn: `json`, `re`, `logging`
- `json.JSONDecoder.raw_decode()` là API chuẩn của Python, không phải hack — được thiết kế để decode từ giữa một chuỗi lớn hơn
