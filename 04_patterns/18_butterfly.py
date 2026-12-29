"""Butterfly of stars."""

size = 5
for i in [*range(1, size + 1), *range(size - 1, 0, -1)]:
    print("*" * i + " " * (2 * (size - i)) + "*" * i)
