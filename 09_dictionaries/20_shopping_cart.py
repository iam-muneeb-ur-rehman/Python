"""Total a shopping cart from a price list."""

prices = {"rice": 320, "oil": 560, "sugar": 150}
cart = {"rice": 2, "sugar": 3, "salt": 1}

total = 0
for item, quantity in cart.items():
    if item not in prices:
        print(f"{item}: no price")
        continue
    cost = prices[item] * quantity
    total += cost
    print(f"{item}: {quantity} x {prices[item]} = {cost}")
print("Total:", total)
