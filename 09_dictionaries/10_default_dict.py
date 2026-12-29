"""defaultdict creates missing values for you."""

from collections import defaultdict

orders = [("Ali", 250), ("Sara", 400), ("Ali", 150)]

totals = defaultdict(int)
history = defaultdict(list)
for name, amount in orders:
    totals[name] += amount
    history[name].append(amount)

print(dict(totals))
print(dict(history))
