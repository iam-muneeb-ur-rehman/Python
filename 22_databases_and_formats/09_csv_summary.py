"""Summarise CSV data without extra packages."""

import csv
from collections import defaultdict

DATA = """day,product,amount
Mon,tea,120
Mon,cake,300
Tue,tea,90
Tue,cake,150
"""

totals = defaultdict(int)
for row in csv.DictReader(DATA.splitlines()):
    totals[row["product"]] += int(row["amount"])

for product, total in totals.items():
    print(f"{product:<6}{total:>5}")
