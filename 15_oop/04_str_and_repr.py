"""Text for users (__str__) and for programmers (__repr__)."""


class Book:
    def __init__(self, title, pages):
        self.title, self.pages = title, pages

    def __str__(self):
        return f"{self.title} ({self.pages} pages)"

    def __repr__(self):
        return f"Book({self.title!r}, {self.pages})"


book = Book("Python Notes", 240)
print(book)
print([book])
