"""Exercise 01: expected bad input."""

raw_turn = "not-a-number"
try:
    turn = int(raw_turn)
    print(f"Turn: {turn}")
except ValueError:
    print(f"Invalid turn value: {raw_turn!r} is not an integer.")
