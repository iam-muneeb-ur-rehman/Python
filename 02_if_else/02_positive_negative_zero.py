"""Check the sign of a number."""

for number in (15, -8, 0):
    if number > 0:
        print(number, "is positive")
    elif number < 0:
        print(number, "is negative")
    else:
        print(number, "is zero")
