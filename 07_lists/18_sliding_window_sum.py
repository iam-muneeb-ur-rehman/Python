"""Largest sum of k neighbours with a sliding window."""


def best_window(numbers, k):
    window = best = sum(numbers[:k])
    for i in range(k, len(numbers)):
        window += numbers[i] - numbers[i - k]
        best = max(best, window)
    return best


print(best_window([2, 1, 5, 1, 3, 2], 3))
