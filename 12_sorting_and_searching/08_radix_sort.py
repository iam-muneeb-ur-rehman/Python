"""Radix sort: sort by ones, then tens, then hundreds."""


def radix_sort(numbers):
    place = 1
    while place <= max(numbers):
        buckets = [[] for _ in range(10)]
        for n in numbers:
            buckets[n // place % 10].append(n)
        numbers = [n for bucket in buckets for n in bucket]
        print(f"  after place {place}: {numbers}")
        place *= 10
    return numbers


print(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]))
