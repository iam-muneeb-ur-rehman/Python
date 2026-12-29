"""Swap the rows and columns of a matrix."""

matrix = [[1, 2, 3], [4, 5, 6]]

for row in [list(column) for column in zip(*matrix)]:
    print(row)
