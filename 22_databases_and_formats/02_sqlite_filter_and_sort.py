"""Filter, sort and limit rows."""

import sqlite3

db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row  # read columns by name
db.execute("CREATE TABLE laptops (model TEXT, price INTEGER)")
db.executemany("INSERT INTO laptops VALUES (?, ?)",
               [("Basic", 400), ("Travel", 900), ("Studio", 1800), ("Mini", 250)])

query = "SELECT model, price FROM laptops WHERE price > ? ORDER BY price DESC LIMIT 2"
for row in db.execute(query, (300,)):
    print(row["model"], row["price"])
db.close()
