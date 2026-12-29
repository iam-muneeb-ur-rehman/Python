"""Sort objects by one or more attributes."""

from dataclasses import dataclass
from operator import attrgetter


@dataclass
class Player:
    name: str
    score: int
    age: int


players = [Player("Ali", 50, 22), Player("Sara", 70, 20), Player("Omar", 50, 19)]
for player in sorted(players, key=attrgetter("score", "age")):
    print(player)
