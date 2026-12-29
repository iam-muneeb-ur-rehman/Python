"""Add months to a date and keep it valid."""

from calendar import monthrange
from datetime import date


def add_months(day, count):
    years, month = divmod(day.month - 1 + count, 12)
    year, month = day.year + years, month + 1
    last_day = monthrange(year, month)[1]
    return date(year, month, min(day.day, last_day))


print(add_months(date(2026, 1, 31), 1))
print(add_months(date(2026, 11, 15), 3))
print(add_months(date(2026, 3, 31), -1))
