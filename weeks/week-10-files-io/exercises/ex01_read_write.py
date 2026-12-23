"""Exercise 01: pathlib and UTF-8 text."""

from pathlib import Path

WEEK_ROOT = Path(__file__).resolve().parents[1]
path = WEEK_ROOT / ".learner-output" / "week10.txt"
# TODO: tạo thư mục cha.
path.parent.mkdir(parents=True, exist_ok=True)
# TODO: ghi hai dòng với encoding="utf-8".
path.write_text("Dòng thứ nhất\nDòng thứ hai\n", encoding="utf-8")
# TODO: đọc text và in từng dòng với số thứ tự bắt đầu từ 1.
for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
    print(f"{idx}: {line}")
print(path)
