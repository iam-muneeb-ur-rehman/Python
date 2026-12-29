"""Tic-tac-toe between two perfect players (minimax)."""

from functools import lru_cache

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board):
    for a, b, c in LINES:
        if board[a] != "." and board[a] == board[b] == board[c]:
            return board[a]
    return None


@lru_cache(maxsize=None)
def best_move(board, player):
    """Return (score for X, best position)."""
    if winner(board):
        return (1 if winner(board) == "X" else -1), None
    free = [i for i, cell in enumerate(board) if cell == "."]
    if not free:
        return 0, None
    other = "O" if player == "X" else "X"
    options = [(best_move(board[:i] + player + board[i + 1:], other)[0], i) for i in free]
    return max(options) if player == "X" else min(options)


board, player = "." * 9, "X"
while not winner(board) and "." in board:
    move = best_move(board, player)[1]
    board = board[:move] + player + board[move + 1:]
    player = "O" if player == "X" else "X"

for row in range(0, 9, 3):
    print(" ".join(board[row:row + 3]))
print("Winner:", winner(board) or "nobody, as expected")
