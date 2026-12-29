"""Diamond of stars."""

size = 5
for i in [*range(1, size + 1), *range(size - 1, 0, -1)]:
    print(" " * (size - i) + "*" * (2 * i - 1))
