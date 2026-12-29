"""Change and delete rows."""

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE stock (item TEXT, quantity INTEGER)")
db.executemany("INSERT INTO stock VALUES (?, ?)", [("pen", 10), ("book", 0), ("bag", 3)])

updated = db.execute("UPDATE stock SET quantity = quantity - 2 WHERE item = 'pen'").rowcount
deleted = db.execute("DELETE FROM stock WHERE quantity = 0").rowcount

print(f"{updated} updated, {deleted} deleted")
print(db.execute("SELECT * FROM stock").fetchall())
db.close()
