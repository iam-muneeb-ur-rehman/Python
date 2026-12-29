"""A first-order low-pass filter keeps slow changes."""

import math

RATE = 1000


def low_pass(samples, cutoff_hz):
    dt, rc = 1 / RATE, 1 / (2 * math.pi * cutoff_hz)
    alpha, output = dt / (rc + dt), 0.0
    for sample in samples:
        output += alpha * (sample - output)
        yield output


for frequency in (2, 10, 100):
    wave = [math.sin(2 * math.pi * frequency * n / RATE) for n in range(RATE)]
    filtered = list(low_pass(wave, cutoff_hz=10))
    print(f"{frequency:>3} Hz passes at {max(filtered[RATE // 2:]):.0%}")
