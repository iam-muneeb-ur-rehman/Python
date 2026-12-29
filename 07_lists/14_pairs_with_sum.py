"""Find all pairs that add up to a target."""


def pairs(numbers, target):
    seen, found = set(), []
    for n in numbers:
        if target - n in seen:
            found.append((target - n, n))
        seen.add(n)
    return found


print(pairs([2, 7, 4, 5, 11, 15, -2], 9))
