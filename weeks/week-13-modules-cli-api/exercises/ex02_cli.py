"""Bài 02 — thêm argparse --turn và kiểm lỗi người dùng."""

import argparse


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description="Bộ đếm lượt học")
    result.add_argument("--turn", type=int, required=True, help="Số lượt hiện tại")
    return result


def main() -> None:
    """Parse và in ra số lượt."""
    args = parser().parse_args()
    print(f"Số lượt: {args.turn}")


if __name__ == "__main__":
    main()
