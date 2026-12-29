"""Return several values from one function."""


def min_max_mean(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


low, high, mean = min_max_mean([4, 8, 15, 16, 23, 42])
print(f"min={low}, max={high}, mean={mean}")
