"""Tuples hold values that should not change."""

point = (3, 4)
x, y = point
single = (5,)  # the comma makes it a tuple

print(x, y, len(point), type(single).__name__)

try:
    point[0] = 10
except TypeError as error:
    print("TypeError:", error)
