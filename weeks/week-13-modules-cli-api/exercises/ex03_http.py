"""Bài 03 — đọc HTTP response GIẢ, không gọi urlopen/network."""

from bot_course.http_foundation import parse_json_response

FIXTURE = b'{"lesson": 13}'


def main() -> None:
    """Assert lesson==13 và xử lý status 500 bằng except ValueError."""
    data = parse_json_response(200, FIXTURE)
    print(data)
    print("Lesson:", data["lesson"])
    assert data["lesson"] == 13

    try:
        parse_json_response(500, b'{"error": "server"}')
    except ValueError as exc:
        print(f"Lỗi HTTP được xử lý: {exc}")


if __name__ == "__main__":
    main()
