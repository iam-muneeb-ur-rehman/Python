"""Join two tables on a shared column."""

import pandas as pd

people = pd.DataFrame({"id": [1, 2, 3], "name": ["Ali", "Sara", "Omar"]})
payments = pd.DataFrame({"id": [1, 1, 3], "amount": [200, 50, 70]})

print(people.merge(payments, on="id"))

everyone = people.merge(payments, on="id", how="left")
print("Without a payment:", everyone.loc[everyone["amount"].isna(), "name"].tolist())
