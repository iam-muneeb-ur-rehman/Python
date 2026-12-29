"""Sample a signal too slowly and it looks like another one."""

import math


def sample(frequency, rate, count=8):
    return [round(math.sin(2 * math.pi * frequency * n / rate), 3) for n in range(count)]


real, alias = sample(7, rate=10), sample(-3, rate=10)
print("7 Hz sampled 10 times a second:", real)
print("Same samples as 3 Hz (inverted):", real == alias)
print("Rule: sample more than twice as fast as the highest frequency")
