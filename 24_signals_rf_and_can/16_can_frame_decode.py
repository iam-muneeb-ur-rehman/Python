"""Decode speed and engine data from a CAN frame (made-up layout)."""

from typing import NamedTuple


class Signal(NamedTuple):
    start: int  # first bit, little-endian
    length: int
    scale: float
    offset: float = 0


SIGNALS = {
    "speed_kmh": Signal(0, 16, 0.01),
    "engine_rpm": Signal(16, 16, 0.25),
    "coolant_c": Signal(32, 8, 1, -40),
    "brake": Signal(40, 1, 1),
}


def decode(data):
    bits = int.from_bytes(data, "little")
    values = {}
    for name, signal in SIGNALS.items():
        raw = (bits >> signal.start) & ((1 << signal.length) - 1)
        values[name] = raw * signal.scale + signal.offset
    return values


frame = bytes.fromhex("40 1F 20 1C 82 01 00 00")
for name, value in decode(frame).items():
    print(f"{name:<11}{value:g}")
