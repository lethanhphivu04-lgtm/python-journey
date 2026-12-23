"""Exercise 03: JSON-compatible replay data."""

import json
from pathlib import Path

WEEK_ROOT = Path(__file__).resolve().parents[1]
path = WEEK_ROOT / ".learner-output" / "replay.json"
replay = {
    "format": "COURSE LOCAL FORMAT",
    "production_compatibility": "NOT VUACOC PRODUCTION FORMAT",
    "turns": [],
}
# TODO: tạo thư mục cha trước khi ghi file.
path.parent.mkdir(parents=True, exist_ok=True)
# TODO: lưu replay với ensure_ascii=False và indent=2.
path.write_text(json.dumps(replay, ensure_ascii=False, indent=2), encoding="utf-8")
# TODO: tải lại và kiểm tra cả hai nhãn trước khi đọc turns.
loaded = json.loads(path.read_text(encoding="utf-8"))
assert loaded.get("format") == "COURSE LOCAL FORMAT"
assert loaded.get("production_compatibility") == "NOT VUACOC PRODUCTION FORMAT"
print(loaded["turns"])
