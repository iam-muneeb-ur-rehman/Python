"""Estimate pi with random points in a square."""

import random

random.seed(1)
points = 200_000
inside = 0
for _ in range(points):
    x, y = random.random(), random.random()
    inside += x * x + y * y <= 1

print(f"pi is about {4 * inside / points:.4f}")
