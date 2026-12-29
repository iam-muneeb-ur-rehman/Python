"""Read TOML settings (Python 3.11+)."""

import tomllib

TEXT = """
title = "Weather station"

[sensor]
interval = 30
units = ["C", "hPa"]
"""

data = tomllib.loads(TEXT)
print(data["title"], data["sensor"]["interval"], data["sensor"]["units"])
