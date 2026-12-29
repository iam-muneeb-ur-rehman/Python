"""Add thousands separators with a lookahead."""

import re

for number in ("7", "1234", "1234567890"):
    print(re.sub(r"(?<=\d)(?=(?:\d{3})+\b)", ",", number))
