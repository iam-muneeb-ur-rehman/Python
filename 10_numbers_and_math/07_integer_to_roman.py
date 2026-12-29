"""Integer to Roman numerals."""

NUMERALS = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
            (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def to_roman(n):
    result = ""
    for value, symbol in NUMERALS:
        count, n = divmod(n, value)
        result += symbol * count
    return result


for n in (4, 49, 1994, 2026):
    print(n, to_roman(n))
