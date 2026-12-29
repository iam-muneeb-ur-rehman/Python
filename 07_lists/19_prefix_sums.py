"""Answer range-sum questions quickly with prefix sums."""

from itertools import accumulate

numbers = [3, 1, 4, 1, 5, 9, 2, 6]
prefix = [0, *accumulate(numbers)]


def range_sum(start, end):
    """Sum of numbers[start:end]."""
    return prefix[end] - prefix[start]


print(prefix)
print(range_sum(2, 6), sum(numbers[2:6]))
