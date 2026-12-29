"""Turn text into an integer without int()."""


def to_integer(text):
    text = text.strip()
    sign = -1 if text.startswith("-") else 1
    value = 0
    for ch in text.lstrip("+-"):
        if not "0" <= ch <= "9":
            raise ValueError(f"not a number: {text!r}")
        value = value * 10 + ord(ch) - ord("0")
    return sign * value


print(to_integer("2026") + 1)
print(to_integer(" -45 "))
