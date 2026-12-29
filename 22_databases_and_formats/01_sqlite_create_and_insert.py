"""Create a table and add rows with SQLite."""

import sqlite3

db = sqlite3.connect(":memory:")  # use a file name to keep the data
db.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, marks INTEGER)")
db.executemany("INSERT INTO students (name, marks) VALUES (?, ?)",
               [("Ali", 72), ("Sara", 91), ("Omar", 65)])

for row in db.execute("SELECT * FROM students"):
    print(row)
db.close()
