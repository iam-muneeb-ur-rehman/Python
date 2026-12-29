"""Comb sort: bubble sort that starts with items far apart."""


def comb_sort(items):
    items = items[:]
    gap, swapped = len(items), True
    while gap > 1 or swapped:
        gap = max(1, int(gap / 1.3))
        swapped = False
        for i in range(len(items) - gap):
            if items[i] > items[i + gap]:
                items[i], items[i + gap] = items[i + gap], items[i]
                swapped = True
    return items


print(comb_sort([8, 4, 1, 56, 3, -44, 23, -6, 28, 0]))
