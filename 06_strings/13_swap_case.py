"""Swap upper and lower case by hand."""

text = "PyThOn 3.13"
swapped = "".join(ch.lower() if ch.isupper() else ch.upper() for ch in text)

print(swapped)
print(swapped == text.swapcase())
