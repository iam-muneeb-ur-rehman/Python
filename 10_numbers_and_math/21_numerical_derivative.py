"""Slope of a function with a central difference."""

import math


def derivative(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


print(f"{derivative(math.sin, 0):.6f} (exact: 1)")
print(f"{derivative(lambda x: x ** 3, 2):.6f} (exact: 12)")
