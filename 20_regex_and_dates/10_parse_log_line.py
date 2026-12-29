"""Turn a web server log line into a dictionary."""

import re

LINE = '10.0.0.5 - - [29/Dec/2026:16:43:10 +0500] "GET /index.html HTTP/1.1" 200 5123'
PATTERN = re.compile(
    r"(?P<ip>\S+) \S+ \S+ "
    r"\[(?P<time>[^]]+)\] "
    r'"(?P<request>[^"]*)" '
    r"(?P<status>\d+) (?P<size>\d+)"
)

for key, value in PATTERN.match(LINE).groupdict().items():
    print(f"{key:<8}{value}")
