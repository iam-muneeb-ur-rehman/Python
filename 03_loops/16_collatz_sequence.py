"""Collatz sequence: halve even numbers, triple odd ones and add 1."""

n = 13
steps = [n]
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    steps.append(n)

print(" -> ".join(map(str, steps)))
print("Steps:", len(steps) - 1)
