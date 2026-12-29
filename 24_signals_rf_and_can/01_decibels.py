"""Convert between power ratios, decibels and watts."""

import math


def to_db(ratio):
    return 10 * math.log10(ratio)


def dbm_to_watts(dbm):
    return 10 ** (dbm / 10) / 1000


for ratio in (2, 10, 1000, 0.5):
    print(f"{ratio}x = {to_db(ratio):+.1f} dB")

for dbm in (0, 30, -90):
    print(f"{dbm} dBm = {dbm_to_watts(dbm):.3g} W")
