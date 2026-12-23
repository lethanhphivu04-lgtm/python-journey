"""Bài tập Tuần 12 — Sinh viên tự viết bốn phép kiểm thử.

Các phép kiểm tra ban đầu CỐ Ý FAIL để không tạo kết quả PASS giả.
Hãy thay mỗi pytest.fail(...) bằng câu lệnh tự viết.
"""

import pytest

from decision import choose_action, validate_turn


def test_normal_case() -> None:
    # Arrange
    position, goal = 1, 4
    # Act
    action = choose_action(position, goal)
    # Assert
    assert action == "right"


def test_edge_case_at_goal() -> None:
    assert choose_action(3, 3) == "wait"


def test_invalid_turn() -> None:
    with pytest.raises(ValueError):
        validate_turn(0)


def test_regression_position_past_goal_moves_left() -> None:
    assert choose_action(4, 1) == "left"
