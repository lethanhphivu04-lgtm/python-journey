"""Bài 2: thay chiến lược Bot bằng composition thay vì kế thừa."""


class Bot:
    def __init__(self, strategy) -> None:
        self.strategy = strategy

    def choose_action(self, state: dict[str, int]) -> str:
        return self.strategy(state)


def defensive(state: dict[str, int]) -> str:
    """Đứng yên khi đối thủ ở cách tối đa 1 ô; nếu không thì hướng tới đích."""
    pos = state["position"]
    goal = state["goal"]
    opp = state.get("opponent_position")
    if opp is not None and abs(pos - opp) <= 1:
        return "wait"
    return balanced(state)


def balanced(state: dict[str, int]) -> str:
    """Đi về goal ở cả hai chiều; tại goal thì đứng yên."""
    pos = state["position"]
    goal = state["goal"]
    if pos == goal:
        return "wait"
    return "right" if pos < goal else "left"


def aggressive(state: dict[str, int]) -> str:
    """Trong mô hình 1 chiều cơ bản, vẫn đi về đích như balanced."""
    return balanced(state)
