"""Exercise 03: reproduce and fix a defect."""


def distance(position: int, goal: int) -> int:
    result = abs(position - goal)
    assert result >= 0, "Distance must be non-negative"
    return result


print(distance(1, 4))
