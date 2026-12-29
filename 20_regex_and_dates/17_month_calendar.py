"""Print the calendar of a month."""

import calendar

print(calendar.TextCalendar(firstweekday=calendar.MONDAY).formatmonth(2026, 12))
print("Leap years:", [year for year in range(2020, 2040) if calendar.isleap(year)])
