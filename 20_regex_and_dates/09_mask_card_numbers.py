"""Hide all but the last four digits of card numbers."""

import re

text = "Paid with 4111 1111 1111 1111 yesterday"
print(re.sub(r"\b(?:\d{4}[ -]?){3}(\d{4})\b", r"**** **** **** \1", text))
