"""Rotate a list to the right."""


def rotate(items, steps):
    steps %= len(items)
    return items[-steps:] + items[:-steps] if steps else items[:]


print(rotate([1, 2, 3, 4, 5], 2))
print(rotate([1, 2, 3, 4, 5], 7))
