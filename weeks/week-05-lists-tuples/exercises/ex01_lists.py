"""Exercise 01: list create, read, update and delete."""

subjects = ["Toán", "Văn", "Anh"]

# TODO: append one subject and insert another at index 1.
subjects.append("Lý")
subjects.insert(1, "Hóa")
print(subjects[0], subjects[-1], subjects[1:-1])

# TODO: update the first subject.
subjects[0] = "Toán cao cấp"
print(subjects[0], subjects[-1], subjects[1:-1])

# TODO: remove one known subject and pop the last subject.
subjects.remove("Văn")
subjects.pop()
print(subjects[0], subjects[-1], subjects[1:-1])

print(subjects)
