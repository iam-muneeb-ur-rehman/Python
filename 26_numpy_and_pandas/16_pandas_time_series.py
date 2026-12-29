"""Group dates by week and smooth them."""

import pandas as pd

days = pd.date_range("2026-12-01", periods=14, freq="D")
visits = pd.Series(range(10, 24), index=days)

print(visits.resample("W").sum())
print(visits.rolling(3).mean().tail(2))
