"""Age in full years and months."""

from datetime import date


def age(born, today):
    months = (today.year - born.year) * 12 + today.month - born.month
    if today.day < born.day:  # this month is not complete yet
        months -= 1
    return divmod(months, 12)


for born in (date(2000, 5, 20), date(2000, 12, 31)):
    years, months = age(born, date(2026, 12, 29))
    print(f"born {born}: {years} years and {months} months")
