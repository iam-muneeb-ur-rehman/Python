"""The same moment in several cities (on Windows: pip install tzdata)."""

from datetime import datetime
from zoneinfo import ZoneInfo

meeting = datetime(2026, 12, 29, 16, 0, tzinfo=ZoneInfo("Asia/Karachi"))

for zone in ("Asia/Karachi", "Europe/Berlin", "America/New_York", "Asia/Tokyo"):
    print(f"{zone:<18}{meeting.astimezone(ZoneInfo(zone)):%a %H:%M}")
