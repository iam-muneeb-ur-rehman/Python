"""Counting with collections.Counter."""

from collections import Counter

votes = Counter(["tea", "coffee", "tea", "juice", "tea", "coffee"])
print(votes.most_common(2))

votes.update(["juice", "juice"])
print(votes["juice"], votes["water"])
print(Counter("aab") - Counter("ab"))
