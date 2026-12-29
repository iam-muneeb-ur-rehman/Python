"""Sine wave drawn down the screen."""

import math

for step in range(25):
    offset = int(20 + 18 * math.sin(step * math.pi / 12))
    print(" " * offset + "*")
