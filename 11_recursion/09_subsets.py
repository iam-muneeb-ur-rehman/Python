"""All subsets: take each item or leave it."""


def subsets(items):
    if not items:
        return [[]]
    without = subsets(items[1:])
    return without + [[items[0], *subset] for subset in without]


print(subsets(["a", "b", "c"]))
