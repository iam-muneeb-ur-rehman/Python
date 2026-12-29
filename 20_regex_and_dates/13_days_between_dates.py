"""Days between two dates."""

from datetime import date

start, end = date(2026, 1, 1), date(2026, 12, 29)
days = (end - start).days
print(f"{days} days, or {days // 7} weeks and {days % 7} days")
