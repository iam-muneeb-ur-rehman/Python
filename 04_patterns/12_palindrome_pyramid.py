"""Pyramid of numbers that read the same both ways."""

rows = 5
for i in range(1, rows + 1):
    up = "".join(str(n) for n in range(1, i + 1))
    print(" " * (rows - i) + up + up[-2::-1])
