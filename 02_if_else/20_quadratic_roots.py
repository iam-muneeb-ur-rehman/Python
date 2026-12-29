"""Solve ax^2 + bx + c = 0."""

import cmath


def solve(a, b, c):
    if a == 0:
        return "not a quadratic equation"
    discriminant = b * b - 4 * a * c
    root = cmath.sqrt(discriminant)
    x1, x2 = (-b + root) / (2 * a), (-b - root) / (2 * a)
    if discriminant > 0:
        return f"two real roots: {x1.real:g} and {x2.real:g}"
    if discriminant == 0:
        return f"one real root: {x1.real:g}"
    return f"two complex roots: {x1:.2f} and {x2:.2f}"


print(solve(1, -5, 6))
print(solve(1, -4, 4))
print(solve(1, 2, 5))
