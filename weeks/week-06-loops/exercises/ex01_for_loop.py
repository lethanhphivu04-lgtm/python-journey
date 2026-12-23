"""Exercise 01: for, range, enumerate and zip."""

topics = ["loops", "enumerate", "zip"]
scores = [7, 8, 9]

# TODO: print numbers 1 through 5 with range.
for n in range(1, 6):
    print(n)

# TODO: print each topic with a one-based position using enumerate.
for idx, topic in enumerate(topics, start=1):
    print(f"{idx}. {topic}")

# TODO: pair topics and scores with zip(..., strict=True).
for topic, score in zip(topics, scores, strict=True):
    print(f"{topic}: {score}")

print(topics, scores)
