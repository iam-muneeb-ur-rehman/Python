"""Count and list arrangements and selections."""

from itertools import combinations, permutations
from math import comb, perm

team = ["Ali", "Sara", "Omar", "Hina"]

print("Ordered pairs:  ", perm(4, 2), list(permutations(team, 2))[:3], "...")
print("Unordered pairs:", comb(4, 2), list(combinations(team, 2))[:3], "...")
