"""Find the quadrant of a point."""


def quadrant(x, y):
    if x == 0 and y == 0:
        return "origin"
    if x == 0:
        return "on the y-axis"
    if y == 0:
        return "on the x-axis"
    if x > 0:
        return "quadrant 1" if y > 0 else "quadrant 4"
    return "quadrant 2" if y > 0 else "quadrant 3"


for point in ((3, 4), (-2, 5), (-1, -1), (6, -2), (0, 9)):
    print(point, "->", quadrant(*point))
