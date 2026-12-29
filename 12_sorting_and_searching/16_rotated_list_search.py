"""Search a sorted list that was rotated."""


def search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[low] <= items[middle]:  # the left half is sorted
            if items[low] <= target < items[middle]:
                high = middle - 1
            else:
                low = middle + 1
        elif items[middle] < target <= items[high]:
            low = middle + 1
        else:
            high = middle - 1
    return -1


print(search([15, 18, 2, 3, 6, 12], 3))
print(search([15, 18, 2, 3, 6, 12], 7))
