"""Why queries need parameters instead of f-strings."""

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users (name TEXT, city TEXT)")
db.executemany("INSERT INTO users VALUES (?, ?)", [("ali", "Lahore"), ("sara", "Karachi")])

typed = "nobody' OR '1'='1"  # someone could type this into a search box

unsafe = db.execute(f"SELECT * FROM users WHERE name = '{typed}'").fetchall()
safe = db.execute("SELECT * FROM users WHERE name = ?", (typed,)).fetchall()

print("With an f-string:   ", len(unsafe), "rows leak out")
print("With a parameter:   ", len(safe), "rows")
db.close()
