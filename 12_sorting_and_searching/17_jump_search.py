"""Jump search: skip ahead in blocks, then search one block."""

from math import isqrt


def jump_search(items, target):
    block = isqrt(len(items))
    start = 0
    while start + block < len(items) and items[start + block] <= target:
        start += block
    for i in range(start, min(start + block, len(items))):
        if items[i] == target:
            return i
    return -1


numbers = list(range(0, 200, 3))
print(jump_search(numbers, 99), jump_search(numbers, 100))
