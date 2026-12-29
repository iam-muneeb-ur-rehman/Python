"""Time left until the next New Year."""

from datetime import datetime

now = datetime.now()
left = datetime(now.year + 1, 1, 1) - now
hours, rest = divmod(left.seconds, 3600)
print(f"{left.days} days, {hours} hours and {rest // 60} minutes until {now.year + 1}")
