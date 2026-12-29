"""Rearrange a list into its next larger order."""


def next_permutation(items):
    items = items[:]
    i = len(items) - 2
    while i >= 0 and items[i] >= items[i + 1]:
        i -= 1
    if i < 0:
        return items[::-1]  # it was the last order, start again
    j = len(items) - 1
    while items[j] <= items[i]:
        j -= 1
    items[i], items[j] = items[j], items[i]
    return items[:i + 1] + items[:i:-1]


for order in ([1, 2, 3], [1, 3, 2], [3, 2, 1], [1, 5, 1]):
    print(order, "->", next_permutation(order))
