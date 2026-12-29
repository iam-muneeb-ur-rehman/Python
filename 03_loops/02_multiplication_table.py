"""Multiplication table of a number."""

number = 7
for i in range(1, 11):
    print(f"{number} x {i:>2} = {number * i:>2}")
