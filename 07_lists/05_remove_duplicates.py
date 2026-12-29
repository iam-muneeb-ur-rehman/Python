"""Remove duplicates but keep the order."""


def unique(items):
    seen, result = set(), []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


print(unique([3, 1, 3, 2, 1, 5]))
