"""Loop over keys, values and pairs."""

stock = {"pen": 40, "book": 12, "bag": 5}

print("Items:", ", ".join(stock))
print("Total:", sum(stock.values()))
for name, count in stock.items():
    print(f"{name:<5}{count:>3}")
