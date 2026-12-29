"""Expense tracker with a text chart per category."""

from collections import defaultdict

EXPENSES = [("food", 1200), ("fuel", 3000), ("food", 800), ("books", 1500), ("fuel", 500)]

totals = defaultdict(int)
for category, amount in EXPENSES:
    totals[category] += amount

total = sum(totals.values())
for category, amount in sorted(totals.items(), key=lambda item: -item[1]):
    share = amount / total
    print(f"{category:<6}{amount:>6} {'#' * round(share * 40)} {share:.0%}")
print(f"{'total':<6}{total:>6}")
