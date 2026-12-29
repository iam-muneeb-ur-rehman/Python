"""Group rows and total them."""

import pandas as pd

orders = pd.DataFrame({
    "city": ["Lahore", "Karachi", "Lahore", "Karachi"],
    "item": ["tea", "tea", "cake", "cake"],
    "amount": [100, 150, 300, 250],
})

print(orders.groupby("city")["amount"].sum())
print(orders.groupby("item")["amount"].agg(["mean", "max"]))
