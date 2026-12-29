"""Save Python objects with pickle (only open files you trust)."""

import pickle
from dataclasses import dataclass


@dataclass
class Player:
    name: str
    level: int


saved = pickle.dumps([Player("Ali", 3), Player("Sara", 7)])
print(type(saved).__name__, "with", len(saved), "bytes")
print(pickle.loads(saved))
