"""A generator produces one value at a time."""


def squares(limit):
    for n in range(1, limit + 1):
        print(f"  computing {n}")
        yield n * n


for value in squares(3):
    print(value)
