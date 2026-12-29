"""Textbook radar equation: how range depends on target size."""

import math

LIGHT = 299_792_458


def maximum_range(power_w, gain_db, frequency_hz, target_m2, smallest_signal_w):
    gain = 10 ** (gain_db / 10)
    wavelength = LIGHT / frequency_hz
    top = power_w * gain ** 2 * wavelength ** 2 * target_m2
    return (top / ((4 * math.pi) ** 3 * smallest_signal_w)) ** 0.25


for name, area in (("bird", 0.01), ("person", 1), ("car", 100)):
    km = maximum_range(100, 30, 10e9, area, 1e-13) / 1000
    print(f"{name:<7}{km:.1f} km")
