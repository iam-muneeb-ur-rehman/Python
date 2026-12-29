"""Small library: lend books and take them back."""


class Library:
    def __init__(self, titles):
        self.shelf, self.lent = set(titles), {}

    def lend(self, title, reader):
        if title in self.lent:
            return f"{title} is with {self.lent[title]}"
        if title not in self.shelf:
            return f"We do not have {title}"
        self.shelf.remove(title)
        self.lent[title] = reader
        return f"{reader} borrowed {title}"

    def take_back(self, title):
        reader = self.lent.pop(title)
        self.shelf.add(title)
        return f"{reader} returned {title}"


library = Library(["Python Basics", "Antenna Handbook"])
print(library.lend("Antenna Handbook", "Sara"))
print(library.lend("Antenna Handbook", "Omar"))
print(library.lend("Cooking", "Omar"))
print(library.take_back("Antenna Handbook"))
print(library.lend("Antenna Handbook", "Omar"))
