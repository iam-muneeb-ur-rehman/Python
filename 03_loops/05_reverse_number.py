"""Reverse the digits of a number without using strings."""

number = 12345
reversed_number = 0

n = number
while n > 0:
    n, digit = divmod(n, 10)
    reversed_number = reversed_number * 10 + digit

print(number, "->", reversed_number)
