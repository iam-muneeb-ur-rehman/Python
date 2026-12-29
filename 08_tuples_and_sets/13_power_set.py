"""All subsets of a set."""

from itertools import chain, combinations


def power_set(items):
    items = list(items)
    return chain.from_iterable(combinations(items, size) for size in range(len(items) + 1))


print(list(power_set([1, 2, 3])))
