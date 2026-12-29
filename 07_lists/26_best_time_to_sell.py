"""Largest profit from one purchase and one later sale."""

prices = [7, 1, 5, 3, 6, 4]

lowest, profit = prices[0], 0
for price in prices:
    lowest = min(lowest, price)
    profit = max(profit, price - lowest)

print("Best profit:", profit)
