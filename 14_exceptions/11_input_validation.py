"""Validate text and explain what is wrong with it."""


def parse_age(text):
    try:
        age = int(text)
    except ValueError:
        raise ValueError(f"{text!r} is not a whole number") from None
    if not 0 <= age <= 130:
        raise ValueError(f"{age} is not a realistic age")
    return age


for text in ("34", "abc", "250"):
    try:
        print("Accepted:", parse_age(text))
    except ValueError as error:
        print("Rejected:", error)
