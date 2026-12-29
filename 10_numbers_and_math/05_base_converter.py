"""Convert an integer to any base from 2 to 36."""

from string import ascii_uppercase, digits

SYMBOLS = digits + ascii_uppercase


def to_base(n, base):
    result = ""
    while True:
        n, remainder = divmod(n, base)
        result = SYMBOLS[remainder] + result
        if n == 0:
            return result


for base in (2, 8, 16, 36):
    text = to_base(2026, base)
    print(f"base {base:>2}: {text} -> {int(text, base)}")
