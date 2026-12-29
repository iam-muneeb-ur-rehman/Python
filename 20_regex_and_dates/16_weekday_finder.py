"""Which weekday was it? By formula and with datetime."""

from datetime import date

DAYS = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]


def zeller(day, month, year):
    if month < 3:
        month, year = month + 12, year - 1
    return DAYS[(day + 13 * (month + 1) // 5 + year + year // 4 - year // 100 + year // 400) % 7]


for day, month, year in ((14, 8, 1947), (29, 12, 2026)):
    print(day, month, year, zeller(day, month, year), date(year, month, day).strftime("%A"))
