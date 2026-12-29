"""Assign and test in one step with the walrus operator (:=)."""

import re

for line in ("speed=80", "no data", "speed=120"):
    if match := re.search(r"speed=(\d+)", line):
        print("speed is", match.group(1))

numbers = [3, 8, 1, 9]
print([square for n in numbers if (square := n * n) > 20])
