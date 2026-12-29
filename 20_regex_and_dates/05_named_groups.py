"""Named groups make matches easy to read."""

import re

match = re.search(r"(?P<year>\d{4})-(?P<month>\d\d)-(?P<day>\d\d)", "Built on 2026-12-29.")
print(match["day"], match["month"], match["year"])
print(match.groupdict())
