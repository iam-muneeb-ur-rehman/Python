"""Estimate pi with the Leibniz series."""

total, sign = 0.0, 1
for n in range(100_000):
    total += sign / (2 * n + 1)
    sign = -sign
    if n + 1 in (10, 1000, 100_000):
        print(f"{n + 1:>7} terms: {4 * total:.6f}")
