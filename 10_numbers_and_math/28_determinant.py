"""Determinant of a matrix by expanding the first row."""


def determinant(m):
    if len(m) == 1:
        return m[0][0]
    total = 0
    for column, value in enumerate(m[0]):
        minor = [row[:column] + row[column + 1:] for row in m[1:]]
        total += (-1) ** column * value * determinant(minor)
    return total


print(determinant([[2, 3], [1, 4]]))
print(determinant([[6, 1, 1], [4, -2, 5], [2, 8, 7]]))
