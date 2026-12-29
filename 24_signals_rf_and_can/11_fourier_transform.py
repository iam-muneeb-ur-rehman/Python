"""Find the frequencies inside a signal with a plain DFT."""

import cmath
import math

RATE = 64


def dft(samples):
    size = len(samples)
    return [sum(x * cmath.exp(-2j * math.pi * k * n / size) for n, x in enumerate(samples))
            for k in range(size)]


def signal(t):
    return math.sin(2 * math.pi * 5 * t) + 0.5 * math.sin(2 * math.pi * 12 * t)


samples = [signal(n / RATE) for n in range(RATE)]
for frequency, value in enumerate(dft(samples)[:RATE // 2]):
    strength = 2 * abs(value) / RATE
    if strength > 0.1:
        print(f"{frequency:>3} Hz {'#' * round(strength * 20)} {strength:.2f}")
