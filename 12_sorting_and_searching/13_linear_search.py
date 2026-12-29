"""Linear search: look at every item in turn."""


def linear_search(items, target):
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1


print(linear_search([7, 3, 9, 1], 9))
print(linear_search([7, 3, 9, 1], 5))
