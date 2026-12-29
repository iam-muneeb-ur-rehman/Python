"""The Ackermann function, which grows extremely fast."""


def ackermann(m, n):
    if m == 0:
        return n + 1
    if n == 0:
        return ackermann(m - 1, 1)
    return ackermann(m - 1, ackermann(m, n - 1))


for m in range(4):
    print([ackermann(m, n) for n in range(4)])
