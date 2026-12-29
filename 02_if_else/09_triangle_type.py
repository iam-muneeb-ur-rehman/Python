"""Classify a triangle by its sides."""


def triangle_type(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        return "not a triangle"
    if a == b == c:
        return "equilateral"
    if a == b or b == c or a == c:
        return "isosceles"
    return "scalene"


for sides in ((5, 5, 5), (5, 5, 8), (3, 4, 5), (1, 2, 9)):
    print(sides, "->", triangle_type(*sides))
