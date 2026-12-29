"""Add the digits of a number until one digit is left."""

number = 98765
while number >= 10:
    digits = [int(d) for d in str(number)]
    print(" + ".join(map(str, digits)), "=", sum(digits))
    number = sum(digits)

print("Digital root:", number)
