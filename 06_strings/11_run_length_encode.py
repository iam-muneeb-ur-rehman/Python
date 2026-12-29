"""Run-length encoding: aaab becomes 3a1b."""

from itertools import groupby


def encode(text):
    return "".join(f"{len(list(group))}{ch}" for ch, group in groupby(text))


for text in ("aaabbc", "WWWWWWWB", "abc"):
    print(text, "->", encode(text))
