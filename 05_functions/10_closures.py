"""A closure remembers the variables around it."""


def make_counter(start=0):
    count = start

    def next_value():
        nonlocal count
        count += 1
        return count

    return next_value


tickets = make_counter(100)
visitors = make_counter()
print(tickets(), tickets(), visitors(), tickets())
