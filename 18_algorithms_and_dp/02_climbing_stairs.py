"""Ways to climb stairs with steps of 1 or 2."""


def ways(stairs):
    a, b = 1, 1
    for _ in range(stairs - 1):
        a, b = b, a + b
    return b


print([ways(n) for n in range(1, 9)])
