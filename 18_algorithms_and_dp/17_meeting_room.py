"""Greedy: fit as many meetings as possible into one room."""


def select(meetings):
    chosen, free_from = [], 0
    for start, end in sorted(meetings, key=lambda meeting: meeting[1]):
        if start >= free_from:
            chosen.append((start, end))
            free_from = end
    return chosen


print(select([(9, 10), (9, 12), (10, 11), (11, 14), (13, 15), (14, 16)]))
