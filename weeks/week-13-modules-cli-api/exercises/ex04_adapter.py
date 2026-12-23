"""Bài 04 — thực hành kiểm input trước khi gọi Bot Core."""

from bot_course.adapter import course_local_action


def main() -> None:
    """In hành động và thử trường hợp bị từ chối."""
    res = course_local_action({"position": 3, "goal": 1})
    print("Action:", res["action"])
    assert res["action"] == "left"

    try:
        course_local_action({"position": True, "goal": 1})
    except ValueError as exc:
        print(f"Đã từ chối input không hợp lệ: {exc}")


if __name__ == "__main__":
    main()
