"""Compound interest, year by year."""

balance, rate = 50_000, 8

for year in range(1, 6):
    balance *= 1 + rate / 100
    print(f"Year {year}: {balance:,.2f}")
