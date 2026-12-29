"""Combine two tables with a join."""

import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE orders (customer_id INTEGER, item TEXT);
    INSERT INTO customers VALUES (1, 'Ali'), (2, 'Sara'), (3, 'Omar');
    INSERT INTO orders VALUES (1, 'lamp'), (1, 'desk'), (2, 'chair');
""")

query = """
    SELECT name, COUNT(item) FROM customers
    LEFT JOIN orders ON orders.customer_id = customers.id
    GROUP BY customers.id
"""
for name, count in db.execute(query):
    print(name, "ordered", count)
db.close()
