"""Perfect numbers equal the sum of their divisors."""

for n in range(2, 1000):
    divisors = [d for d in range(1, n // 2 + 1) if n % d == 0]
    if sum(divisors) == n:
        print(n, "=", " + ".join(map(str, divisors)))
