"""Counting sort for small whole numbers."""


def counting_sort(numbers):
    counts = [0] * (max(numbers) + 1)
    for n in numbers:
        counts[n] += 1
    return [n for n, count in enumerate(counts) for _ in range(count)]


print(counting_sort([4, 2, 2, 8, 3, 3, 1]))
