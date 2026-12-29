"""Element that fills more than half of a list (Boyer-Moore vote)."""


def majority(items):
    candidate, votes = None, 0
    for item in items:
        if votes == 0:
            candidate = item
        votes += 1 if item == candidate else -1
    return candidate if items.count(candidate) > len(items) // 2 else None


print(majority([2, 2, 1, 1, 2, 2, 3]))
print(majority([1, 2, 3]))
