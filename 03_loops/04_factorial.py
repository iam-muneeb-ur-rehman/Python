"""Factorial with a loop."""

for n in (0, 5, 10):
    result = 1
    for i in range(2, n + 1):
        result *= i
    print(f"{n}! = {result}")
