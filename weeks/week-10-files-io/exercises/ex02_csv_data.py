"""Exercise 02: CSV match summary."""

import csv
from pathlib import Path

WEEK_ROOT = Path(__file__).resolve().parents[1]
path = WEEK_ROOT / ".learner-output" / "match_summary.csv"
rows = [{"bot": "student", "wins": 2}, {"bot": "wait", "wins": 0}]
# TODO: tạo thư mục cha trước khi mở file.
path.parent.mkdir(parents=True, exist_ok=True)
# TODO: ghi header và rows bằng csv.DictWriter.
with path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["bot", "wins"])
    writer.writeheader()
    writer.writerows(rows)
# TODO: tải rows bằng csv.DictReader rồi in kết quả.
with path.open("r", newline="", encoding="utf-8") as f:
    loaded = list(csv.DictReader(f))
print(loaded)
