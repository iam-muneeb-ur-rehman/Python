"""Area under a curve with the trapezoid rule."""

import math


def integrate(f, a, b, steps=1000):
    h = (b - a) / steps
    middle = sum(f(a + i * h) for i in range(1, steps))
    return h * ((f(a) + f(b)) / 2 + middle)


print(f"{integrate(math.sin, 0, math.pi):.6f} (exact answer: 2)")
