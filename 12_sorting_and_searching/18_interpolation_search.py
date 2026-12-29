"""Interpolation search: guess the position from the value."""


def interpolation_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high and items[low] <= target <= items[high]:
        if items[low] == items[high]:
            return low
        guess = low + (target - items[low]) * (high - low) // (items[high] - items[low])
        if items[guess] == target:
            return guess
        if items[guess] < target:
            low = guess + 1
        else:
            high = guess - 1
    return -1


print(interpolation_search(list(range(10, 1000, 10)), 730))
print(interpolation_search([1, 3, 9, 27, 81], 10))
