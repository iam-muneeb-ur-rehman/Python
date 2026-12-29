"""Contact book stored in SQLite."""

import sqlite3


class ContactBook:
    def __init__(self, file=":memory:"):
        self.db = sqlite3.connect(file)
        self.db.execute("CREATE TABLE IF NOT EXISTS contacts (name TEXT UNIQUE, email TEXT)")

    def save(self, name, email):
        self.db.execute("INSERT OR REPLACE INTO contacts VALUES (?, ?)", (name, email))
        self.db.commit()

    def search(self, text):
        query = "SELECT name, email FROM contacts WHERE name LIKE ? ORDER BY name"
        return self.db.execute(query, (f"%{text}%",)).fetchall()


book = ContactBook()
book.save("Sara Khan", "sara@example.com")
book.save("Hina Khan", "hina@example.com")
book.save("Sara Khan", "sara.khan@example.com")  # replaces the old entry

for name, email in book.search("khan"):
    print(name, email)
