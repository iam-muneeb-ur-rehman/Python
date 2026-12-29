"""Harshad numbers are divisible by the sum of their digits."""

harshad = [n for n in range(10, 120) if n % sum(map(int, str(n))) == 0]
print(harshad)
