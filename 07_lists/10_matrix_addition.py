"""Add two matrices."""

a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]

result = [[x + y for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]
for row in result:
    print(row)
