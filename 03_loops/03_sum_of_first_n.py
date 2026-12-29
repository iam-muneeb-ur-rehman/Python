"""Sum of the first n numbers: loop and formula."""

n = 100
total = 0
for i in range(1, n + 1):
    total += i

print("Loop:   ", total)
print("Formula:", n * (n + 1) // 2)
