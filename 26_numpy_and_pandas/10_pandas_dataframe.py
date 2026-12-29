"""Build a table, add a column and describe it."""

import pandas as pd

table = pd.DataFrame({
    "name": ["Ali", "Sara", "Omar"],
    "maths": [72, 91, 65],
    "physics": [68, 88, 75],
})
table["average"] = table[["maths", "physics"]].mean(axis=1)

print(table)
print(table.describe().loc[["mean", "max"]].round(1))
