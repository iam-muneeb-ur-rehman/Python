"""Roman numerals to integer."""

VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def from_roman(text):
    total = 0
    for symbol, following in zip(text, text[1:] + " "):
        value = VALUES[symbol]
        # a smaller symbol before a larger one is subtracted
        total += -value if value < VALUES.get(following, 0) else value
    return total


for text in ("IV", "XLIX", "MCMXCIV", "MMXXVI"):
    print(text, from_roman(text))
