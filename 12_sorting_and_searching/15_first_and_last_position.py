"""First and last position of a value in a sorted list."""

from bisect import bisect_left, bisect_right


def positions(items, target):
    first, last = bisect_left(items, target), bisect_right(items, target) - 1
    return (first, last) if first <= last else None


print(positions([1, 2, 4, 4, 4, 7, 9], 4))
print(positions([1, 2, 4, 4, 4, 7, 9], 5))
