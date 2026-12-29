"""Check for a leap year."""


def is_leap(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


for year in (1900, 2000, 2024, 2026):
    print(year, "is a leap year" if is_leap(year) else "is not a leap year")
