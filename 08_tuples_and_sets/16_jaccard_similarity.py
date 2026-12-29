"""Similarity of two texts: shared words divided by all words."""


def jaccard(a, b):
    a, b = set(a.lower().split()), set(b.lower().split())
    return len(a & b) / len(a | b)


print(round(jaccard("radar finds the target", "the radar tracks the target"), 2))
