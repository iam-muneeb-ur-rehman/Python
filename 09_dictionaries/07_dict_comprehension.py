"""Build dictionaries with a comprehension."""

print({n: n ** 3 for n in range(1, 6)})

prices = {"pen": 20, "bag": 1500, "book": 400}
print({name: price for name, price in prices.items() if price > 100})
