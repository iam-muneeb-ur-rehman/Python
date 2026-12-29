"""Write and read CSV with the csv module."""

import csv
import io

rows = [{"name": "Ali", "city": "Lahore"}, {"name": "Sara", "city": "Karachi, Sindh"}]

file = io.StringIO()  # works like an open file
writer = csv.DictWriter(file, fieldnames=["name", "city"], lineterminator="\n")
writer.writeheader()
writer.writerows(rows)
print(file.getvalue())

file.seek(0)
for row in csv.DictReader(file):
    print(row["name"], "lives in", row["city"])
