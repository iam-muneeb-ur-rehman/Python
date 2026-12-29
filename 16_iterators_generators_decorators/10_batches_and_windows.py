"""Take items in batches and in sliding windows."""

from itertools import islice, pairwise


def batches(items, size):
    iterator = iter(items)
    while batch := tuple(islice(iterator, size)):
        yield batch


def windows(items, size):
    for i in range(len(items) - size + 1):
        yield items[i:i + size]


print(list(batches(range(7), 3)))
print(list(windows([1, 2, 3, 4], 3)))
print(list(pairwise([1, 4, 9, 16])))
