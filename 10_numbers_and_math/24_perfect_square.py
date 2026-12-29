"""Check for a perfect square without rounding errors."""

from math import isqrt

for n in (16, 26, 10 ** 30, 10 ** 30 + 1):
    print(n, isqrt(n) ** 2 == n)
