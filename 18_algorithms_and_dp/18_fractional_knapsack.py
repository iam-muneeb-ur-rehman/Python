"""Greedy knapsack for items that can be split."""


def fill(items, capacity):
    total = 0
    for name, weight, value in sorted(items, key=lambda item: item[2] / item[1], reverse=True):
        part = min(weight, capacity)
        if part:
            print(f"  {part} kg of {name}")
        total += value * part / weight
        capacity -= part
    return total


print("Value:", fill([("gold", 10, 60), ("silver", 20, 100), ("copper", 30, 120)], 50))
