"""Can some of the numbers add up to a target?"""


def subset_sum(numbers, target):
    reachable = {0: []}
    for n in numbers:
        for total, used in list(reachable.items()):
            reachable.setdefault(total + n, used + [n])
    return reachable.get(target)


print(subset_sum([3, 34, 4, 12, 5, 2], 9))
print(subset_sum([3, 34, 4, 12, 5, 2], 30))
