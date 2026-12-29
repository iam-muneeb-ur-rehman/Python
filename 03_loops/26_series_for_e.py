"""Estimate e with the series 1 + 1/1! + 1/2! + 1/3! + ..."""

term = total = 1.0
for i in range(1, 11):
    term /= i
    total += term
    print(f"after 1/{i}!: {total:.8f}")
