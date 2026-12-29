"""Turn rows into a summary table."""

import pandas as pd

sales = pd.DataFrame({
    "month": ["Jan", "Jan", "Feb", "Feb", "Feb"],
    "product": ["pen", "bag", "pen", "bag", "pen"],
    "amount": [10, 40, 15, 35, 5],
})

print(sales.pivot_table(index="month", columns="product", values="amount", aggfunc="sum", sort=False))
