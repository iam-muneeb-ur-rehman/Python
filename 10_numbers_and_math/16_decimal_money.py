"""Exact decimal arithmetic for money."""

from decimal import ROUND_HALF_UP, Decimal

price = Decimal("19.99")
total = price * 3 * Decimal("1.17")  # with 17% tax

print(total)
print(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
print(0.1 * 3, Decimal("0.1") * 3)
