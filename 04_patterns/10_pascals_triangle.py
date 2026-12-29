"""Pascal's triangle: each number is the sum of the two above it."""

rows = 7
row = [1]
for i in range(rows):
    print("  " * (rows - i - 1) + "".join(f"{n:^4}" for n in row))
    row = [1, *(a + b for a, b in zip(row, row[1:])), 1]
