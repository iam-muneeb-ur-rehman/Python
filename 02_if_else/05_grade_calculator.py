"""Turn marks into a letter grade."""


def grade(marks):
    if not 0 <= marks <= 100:
        return "invalid"
    if marks >= 85:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 55:
        return "C"
    if marks >= 40:
        return "D"
    return "F"


for marks in (92, 71, 55, 39, 120):
    print(marks, "->", grade(marks))
