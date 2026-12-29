"""Fewest edits that turn one word into another."""


def edit_distance(a, b):
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        current = [i]
        for j, y in enumerate(b, start=1):
            delete, insert, replace = previous[j] + 1, current[-1] + 1, previous[j - 1] + (x != y)
            current.append(min(delete, insert, replace))
        previous = current
    return previous[-1]


print(edit_distance("kitten", "sitting"))
print(edit_distance("radar", "radio"))
