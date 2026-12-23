lst = [100, "apple", 3.14, "banana", 200, None]

new = [i for i in lst if isinstance(i, str)]
print(new)