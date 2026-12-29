"""Keep only the first copy of each character."""

text = "programming"
print("".join(dict.fromkeys(text)))
