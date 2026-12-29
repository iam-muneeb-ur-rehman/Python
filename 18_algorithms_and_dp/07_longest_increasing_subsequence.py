"""Length of the longest increasing subsequence."""

from bisect import bisect_left


def longest_increasing(numbers):
    tails = []  # tails[i] is the smallest end of a run of length i + 1
    for n in numbers:
        position = bisect_left(tails, n)
        tails[position:position + 1] = [n]
    return len(tails)


print(longest_increasing([10, 9, 2, 5, 3, 7, 101, 18]))
