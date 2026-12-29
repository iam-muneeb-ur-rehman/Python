"""Totals and averages with GROUP BY."""

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE sales (city TEXT, amount INTEGER)")
db.executemany("INSERT INTO sales VALUES (?, ?)",
               [("Lahore", 500), ("Karachi", 900), ("Lahore", 300), ("Quetta", 100)])

query = """
    SELECT city, SUM(amount) AS total, AVG(amount) FROM sales
    GROUP BY city HAVING total > 200 ORDER BY total DESC
"""
for city, total, average in db.execute(query):
    print(f"{city:<8} total={total} average={average:.0f}")
db.close()
