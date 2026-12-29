"""A snake that hunts its food by itself."""

import random

SIZE = 8


def distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def free_cells(snake):
    return [(r, c) for r in range(SIZE) for c in range(SIZE) if (r, c) not in snake]


rng = random.Random(3)
snake, food, score = [(4, 4)], (1, 6), 0
for _ in range(60):
    r, c = snake[0]
    moves = [m for m in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)) if m in free_cells(snake)]
    if not moves:
        break
    head = min(moves, key=lambda move: distance(move, food))
    snake.insert(0, head)
    if head == food:
        score += 1
        food = rng.choice(free_cells(snake))
    else:
        snake.pop()

for r in range(SIZE):
    row = ["o" if (r, c) in snake else "." for c in range(SIZE)]
    if r == snake[0][0]:
        row[snake[0][1]] = "@"
    if r == food[0]:
        row[food[1]] = "*"
    print(" ".join(row))
print("score:", score)
