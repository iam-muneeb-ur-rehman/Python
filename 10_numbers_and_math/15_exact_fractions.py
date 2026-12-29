"""Exact fractions instead of rounded decimals."""

from fractions import Fraction

a, b = Fraction(1, 3), Fraction(1, 6)

print(a + b, a * b, a / b)
print(Fraction("0.125"), Fraction(3.75))
print(0.1 + 0.2 == 0.3, Fraction(1, 10) + Fraction(2, 10) == Fraction(3, 10))
