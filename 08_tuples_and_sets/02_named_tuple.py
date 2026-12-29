"""Tuples with named fields."""

from typing import NamedTuple


class Target(NamedTuple):
    name: str
    range_km: float
    bearing: int = 0


target = Target("drone", 4.2, 135)
print(target)
print(target.name, target.range_km)
print(target._replace(range_km=3.9))
