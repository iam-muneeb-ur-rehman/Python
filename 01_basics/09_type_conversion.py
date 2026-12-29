"""Convert between int, float, str, bool and list."""

print(int("42") + 1)
print(float("3.5") * 2)
print(str(99) + " runs")
print(int(9.99))  # cuts the decimals, it does not round
print(bool(0), bool(""), bool("no"))  # any non-empty text is True
print(list("abc"))
