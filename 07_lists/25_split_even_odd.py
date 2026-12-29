"""Split a list by a condition."""

even, odd = [], []
for n in range(1, 11):
    if n % 2 == 0:
        even.append(n)
    else:
        odd.append(n)

print("Even:", even)
print("Odd: ", odd)
