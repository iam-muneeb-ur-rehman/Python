"""Use tuples as dictionary keys."""

board = {(0, 0): "X", (1, 1): "O", (2, 2): "X"}

for row in range(3):
    print(" ".join(board.get((row, column), ".") for column in range(3)))
