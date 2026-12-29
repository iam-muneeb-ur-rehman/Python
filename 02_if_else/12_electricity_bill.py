"""Electricity bill with a rate for each block of units."""


def bill(units):
    if units <= 100:
        return units * 10
    if units <= 300:
        return 100 * 10 + (units - 100) * 15
    return 100 * 10 + 200 * 15 + (units - 300) * 22


for units in (80, 220, 450):
    print(f"{units} units -> Rs {bill(units):,}")
