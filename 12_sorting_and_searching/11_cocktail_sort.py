"""Cocktail sort: bubble sort in both directions."""


def cocktail_sort(items):
    items = items[:]
    start, end = 0, len(items) - 1
    while start < end:
        for i in range(start, end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
        end -= 1
        for i in range(end, start, -1):
            if items[i - 1] > items[i]:
                items[i - 1], items[i] = items[i], items[i - 1]
        start += 1
    return items


print(cocktail_sort([5, 1, 4, 2, 8, 0, 2]))
