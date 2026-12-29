"""Read-only dataclasses can be dictionary keys."""

from dataclasses import FrozenInstanceError, dataclass, replace


@dataclass(frozen=True, order=True)
class Point:
    x: int
    y: int


home = Point(2, 3)
names = {home: "home"}
print(names[Point(2, 3)], Point(1, 9) < home)
print(replace(home, y=10))
try:
    home.x = 5
except FrozenInstanceError as error:
    print("FrozenInstanceError:", error)
