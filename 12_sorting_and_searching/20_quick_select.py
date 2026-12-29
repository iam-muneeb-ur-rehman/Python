"""k-th smallest item without sorting everything."""

import random


def quick_select(items, k):
    """k starts at 1."""
    pivot = random.choice(items)
    smaller = [x for x in items if x < pivot]
    equal = items.count(pivot)
    if k <= len(smaller):
        return quick_select(smaller, k)
    if k <= len(smaller) + equal:
        return pivot
    return quick_select([x for x in items if x > pivot], k - len(smaller) - equal)


numbers = [9, 1, 8, 2, 7, 3, 3]
print("Smallest, median, largest:", [quick_select(numbers, k) for k in (1, 4, 7)])
