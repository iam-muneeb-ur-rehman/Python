"""How much a radio signal weakens over distance."""

import math


def path_loss(km, mhz):
    return 20 * math.log10(km) + 20 * math.log10(mhz) + 32.44


for mhz in (800, 2400, 5800):
    losses = ", ".join(f"{km} km: {path_loss(km, mhz):.1f} dB" for km in (0.1, 1, 10))
    print(f"{mhz} MHz -> {losses}")
