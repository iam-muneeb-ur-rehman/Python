"""Smooth a noisy signal with a moving average."""

import random
from collections import deque


def moving_average(samples, size):
    window = deque(maxlen=size)
    for sample in samples:
        window.append(sample)
        yield sum(window) / len(window)


random.seed(3)
noisy = [20 + random.uniform(-2, 2) for _ in range(12)]
smooth = list(moving_average(noisy, 4))

print("noisy: ", *(f"{x:5.1f}" for x in noisy))
print("smooth:", *(f"{x:5.1f}" for x in smooth))
