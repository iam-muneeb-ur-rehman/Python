"""Classify a point by its nearest neighbours."""

from collections import Counter
from math import dist

POINTS = [
    ((1, 1), "cat"), ((2, 1), "cat"), ((1, 2), "cat"),
    ((6, 5), "dog"), ((7, 7), "dog"), ((6, 6), "dog"),
]


def classify(point, k=3):
    nearest = sorted(POINTS, key=lambda item: dist(point, item[0]))[:k]
    return Counter(label for _, label in nearest).most_common(1)[0][0]


print(classify((2, 2)), classify((6, 4)))
