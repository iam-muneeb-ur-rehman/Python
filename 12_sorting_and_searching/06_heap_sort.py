"""Heap sort: build a max-heap, then take the largest item each time."""


def heap_sort(items):
    items = items[:]

    def sift_down(root, end):
        while (child := 2 * root + 1) < end:
            if child + 1 < end and items[child + 1] > items[child]:
                child += 1
            if items[root] >= items[child]:
                return
            items[root], items[child] = items[child], items[root]
            root = child

    for root in range(len(items) // 2 - 1, -1, -1):
        sift_down(root, len(items))
    for end in range(len(items) - 1, 0, -1):
        items[0], items[end] = items[end], items[0]
        sift_down(0, end)
    return items


print(heap_sort([12, 11, 13, 5, 6, 7]))
