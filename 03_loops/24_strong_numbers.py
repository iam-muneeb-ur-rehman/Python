"""Strong numbers equal the sum of the factorials of their digits."""

from math import factorial

strong = [n for n in range(1, 50_000) if n == sum(factorial(int(d)) for d in str(n))]
print(strong)
