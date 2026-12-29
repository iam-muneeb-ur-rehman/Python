"""Swap two variables with and without a temporary one."""

a, b = 5, 9

temp = a
a = b
b = temp
print("With a temp variable:", a, b)

a, b = b, a
print("With tuple unpacking:", a, b)
