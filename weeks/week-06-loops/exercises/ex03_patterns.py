"""Exercise 03: readable list comprehensions."""

numbers = range(1, 11)

# TODO: build squares for all numbers.
squares: list[int] = [n ** 2 for n in numbers]
# TODO: build even_numbers with one filter.
even_numbers: list[int] = [n for n in numbers if n % 2 == 0]
# TODO: rewrite one comprehension as a normal loop and compare readability.
even_loop: list[int] = []
for n in numbers:
    if n % 2 == 0:
        even_loop.append(n)

print(squares, even_numbers)
