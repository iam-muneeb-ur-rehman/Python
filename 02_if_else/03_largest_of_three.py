"""Find the largest of three numbers without max()."""

a, b, c = 25, 78, 43

if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c

print("Largest:", largest)
