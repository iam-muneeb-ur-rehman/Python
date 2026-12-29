"""Sandglass of stars."""

size = 5
for i in [*range(size, 0, -1), *range(2, size + 1)]:
    print(" " * (size - i) + "* " * i)
