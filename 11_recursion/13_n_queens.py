"""Place queens so that none attacks another."""


def queens(size, placed=()):
    row = len(placed)
    if row == size:
        yield placed
        return
    for column in range(size):
        if all(column != c and abs(column - c) != row - r for r, c in enumerate(placed)):
            yield from queens(size, (*placed, column))


print("Solutions for 8 queens:", sum(1 for _ in queens(8)))
for column in next(queens(6)):
    print(" ".join("Q" if c == column else "." for c in range(6)))
