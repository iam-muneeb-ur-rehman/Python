"""Armstrong numbers: digits raised to their count add up to the number."""

for n in range(10, 10_000):
    digits = str(n)
    if n == sum(int(d) ** len(digits) for d in digits):
        print(n, end=" ")
print()
