"""Compare the speed of three sorting methods."""

import random
from time import perf_counter


def insertion_sort(items):
    items = items[:]
    for i in range(1, len(items)):
        current, j = items[i], i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current
    return items


def quick_sort(items):
    if len(items) <= 1:
        return items
    pivot = items[len(items) // 2]
    return (quick_sort([x for x in items if x < pivot])
            + [x for x in items if x == pivot]
            + quick_sort([x for x in items if x > pivot]))


numbers = [random.randrange(10_000) for _ in range(2_000)]
for sort in (insertion_sort, quick_sort, sorted):
    start = perf_counter()
    result = sort(numbers)
    milliseconds = (perf_counter() - start) * 1000
    assert result == sorted(numbers)
    print(f"{sort.__name__:<15}{milliseconds:8.2f} ms")
