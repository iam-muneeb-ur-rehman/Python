"""Write a number in English words."""

ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen "
        "fourteen fifteen sixteen seventeen eighteen nineteen").split()
TENS = "- - twenty thirty forty fifty sixty seventy eighty ninety".split()
LARGE = ((1_000_000, "million"), (1000, "thousand"), (100, "hundred"))


def words(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    size, name = next((size, name) for size, name in LARGE if n >= size)
    rest = n % size
    return f"{words(n // size)} {name}" + (" " + words(rest) if rest else "")


for n in (7, 42, 310, 2026, 1_250_000):
    print(n, "=", words(n))
