"""Check whether three sides make a right-angled triangle."""

import math

for sides in ((3, 4, 5), (5, 12, 13), (4, 5, 6)):
    a, b, c = sorted(sides)
    if math.isclose(a * a + b * b, c * c):
        print(sides, "is right-angled")
    else:
        print(sides, "is not right-angled")
