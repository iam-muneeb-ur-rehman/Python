"""Binary search in a sorted list, by hand and with bisect."""

from bisect import bisect_left


def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(binary_search(numbers, 23), binary_search(numbers, 24))
print(bisect_left(numbers, 23))
