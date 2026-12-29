"""Find and fill missing values."""

import pandas as pd

temperature = pd.Series([20.0, None, 24.0, None], name="temperature")

print("missing:", int(temperature.isna().sum()))
print("filled with the mean:", temperature.fillna(temperature.mean()).tolist())
print("filled along a line: ", temperature.interpolate().tolist())
print("complete values:     ", temperature.dropna().tolist())
