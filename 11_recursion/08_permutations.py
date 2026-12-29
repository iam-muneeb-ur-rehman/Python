"""All orders of a list of items."""


def permutations(items):
    if len(items) <= 1:
        return [items]
    result = []
    for i, item in enumerate(items):
        for rest in permutations(items[:i] + items[i + 1:]):
            result.append([item, *rest])
    return result


print(permutations([1, 2, 3]))
