"""A Series is a list with labels."""

import pandas as pd

sales = pd.Series({"Mon": 120, "Tue": 90, "Wed": 150})

print(sales)
print("Tuesday:", sales["Tue"], "best day:", sales.idxmax(), "average:", sales.mean())
print("over 100:", sales[sales > 100].index.tolist())
