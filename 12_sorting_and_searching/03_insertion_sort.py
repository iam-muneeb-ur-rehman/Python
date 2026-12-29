"""Insertion sort: slide each item into the sorted part."""


def insertion_sort(items):
    items = items[:]
    for i in range(1, len(items)):
        current, j = items[i], i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current
    return items


print(insertion_sort([12, 11, 13, 5, 6]))
