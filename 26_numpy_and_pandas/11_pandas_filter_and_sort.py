"""Filter rows, sort them and pick columns."""

import pandas as pd

cars = pd.DataFrame({
    "brand": ["Toyota", "Honda", "Suzuki", "Kia"],
    "year": [2019, 2022, 2015, 2023],
    "km": [60, 20, 140, 5],
})

print(cars[(cars["year"] > 2016) & (cars["km"] < 50)])
print(cars.sort_values("km")[["brand", "km"]].head(2))
print(cars.query("year < 2020")["brand"].tolist())
