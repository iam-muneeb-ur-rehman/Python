"""Largest sum of neighbouring numbers (Kadane's algorithm)."""


def maximum_subarray(numbers):
    best = current = numbers[0]
    for n in numbers[1:]:
        current = max(n, current + n)
        best = max(best, current)
    return best


print(maximum_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
