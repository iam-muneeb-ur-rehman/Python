"""Check divisibility by 5 and by 11."""

for number in (55, 25, 33, 7):
    by_5 = number % 5 == 0
    by_11 = number % 11 == 0
    if by_5 and by_11:
        print(number, "is divisible by both")
    elif by_5:
        print(number, "is divisible by 5 only")
    elif by_11:
        print(number, "is divisible by 11 only")
    else:
        print(number, "is divisible by neither")
