"""Income tax with progressive slabs (example rates)."""

SLABS = [(600_000, 0.00), (600_000, 0.05), (1_000_000, 0.15), (float("inf"), 0.25)]


def tax(income):
    total = 0
    for width, rate in SLABS:
        if income <= 0:
            break
        part = min(income, width)
        total += part * rate
        income -= part
    return total


for income in (500_000, 1_000_000, 3_000_000):
    print(f"Income {income:>9,} -> tax {tax(income):>9,.0f}")
