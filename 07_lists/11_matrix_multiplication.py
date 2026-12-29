"""Multiply two matrices with three loops."""


def multiply(a, b):
    rows, columns, inner = len(a), len(b[0]), len(b)
    result = [[0] * columns for _ in range(rows)]
    for i in range(rows):
        for j in range(columns):
            for k in range(inner):
                result[i][j] += a[i][k] * b[k][j]
    return result


for row in multiply([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]):
    print(row)
