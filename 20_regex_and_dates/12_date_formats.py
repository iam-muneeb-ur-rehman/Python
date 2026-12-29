"""The current date and time in several formats."""

from datetime import datetime

now = datetime.now()
print(now.strftime("%d/%m/%Y"))
print(now.strftime("%A, %d %B %Y"))
print(now.strftime("%I:%M %p"))
print(now.isoformat(timespec="seconds"))
