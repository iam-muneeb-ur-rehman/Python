"""Random numbers you can reproduce with a seed."""

import random

random.seed(7)
print("Dice:   ", [random.randint(1, 6) for _ in range(5)])
print("Float:  ", round(random.random(), 3))
print("Choice: ", random.choice(["red", "green", "blue"]))

deck = list(range(1, 6))
random.shuffle(deck)
print("Shuffle:", deck)
