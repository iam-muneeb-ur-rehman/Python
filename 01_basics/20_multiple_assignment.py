"""Unpack several values at once."""

x, y, z = 1, 2, 3
first, *middle, last = [10, 20, 30, 40, 50]
a = b = c = 0

print(x, y, z)
print(first, middle, last)
print(a, b, c)
