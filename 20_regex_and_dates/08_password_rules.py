"""Check a password against a list of patterns."""

import re

RULES = {
    "8 or more characters": r".{8,}",
    "a small letter": r"[a-z]",
    "a capital letter": r"[A-Z]",
    "a digit": r"\d",
    "a symbol": r"[^\w\s]",
}


def missing(password):
    return [rule for rule, pattern in RULES.items() if not re.search(pattern, password)]


print("radar needs:", missing("radar"))
print("Str0ng!Pass needs:", missing("Str0ng!Pass") or "nothing")
