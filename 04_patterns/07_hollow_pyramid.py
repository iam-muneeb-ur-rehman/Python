"""Pyramid with an empty middle."""

rows = 6
for i in range(1, rows + 1):
    if i in (1, rows):
        middle = "*" * (2 * i - 1)
    else:
        middle = "*" + " " * (2 * i - 3) + "*"
    print(" " * (rows - i) + middle)
