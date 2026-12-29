"""Raise a number to a power by repeated multiplication."""

base, exponent = 3, 5
result = 1
for _ in range(exponent):
    result *= base

print(f"{base}^{exponent} = {result}")
