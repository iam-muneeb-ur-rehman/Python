"""Either every step of a transfer happens, or none."""

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE accounts (name TEXT, balance INTEGER CHECK (balance >= 0))")
db.executemany("INSERT INTO accounts VALUES (?, ?)", [("Ali", 100), ("Sara", 50)])
db.commit()


def transfer(source, target, amount):
    change = "UPDATE accounts SET balance = balance + ? WHERE name = ?"
    try:
        with db:  # commits at the end, rolls back after an error
            db.execute(change, (amount, target))
            db.execute(change, (-amount, source))
        return "done"
    except sqlite3.IntegrityError:
        return "refused"


print(transfer("Ali", "Sara", 70))
print(transfer("Ali", "Sara", 70))
print(db.execute("SELECT * FROM accounts").fetchall())
db.close()
