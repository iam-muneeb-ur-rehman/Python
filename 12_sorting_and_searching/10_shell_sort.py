"""Shell sort: insertion sort with a shrinking gap."""


def shell_sort(items):
    items = items[:]
    gap = len(items) // 2
    while gap:
        for i in range(gap, len(items)):
            current, j = items[i], i
            while j >= gap and items[j - gap] > current:
                items[j] = items[j - gap]
                j -= gap
            items[j] = current
        gap //= 2
    return items


print(shell_sort([23, 12, 1, 8, 34, 54, 2, 3]))
