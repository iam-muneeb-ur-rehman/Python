"""Save dates and sets as JSON."""

import json
from datetime import date


def encode(value):
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, set):
        return sorted(value)
    raise TypeError(f"cannot save {type(value).__name__}")


print(json.dumps({"day": date(2026, 12, 29), "ids": {3, 1, 2}}, default=encode))
