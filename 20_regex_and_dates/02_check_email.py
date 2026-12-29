"""A simple check for the shape of an email address."""

import re

PATTERN = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")

for address in ("ali@example.com", "sara.k@mail.example.org", "no-at-sign.com", "a@b"):
    print(f"{address}: {bool(PATTERN.fullmatch(address))}")
