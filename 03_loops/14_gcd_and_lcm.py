"""Greatest common divisor and least common multiple."""

a, b = 84, 36

x, y = a, b
while y:
    x, y = y, x % y

print(f"GCD of {a} and {b}: {x}")
print(f"LCM of {a} and {b}: {a * b // x}")
