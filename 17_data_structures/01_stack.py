"""Stack: last in, first out."""


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from an empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1] if self._items else None

    def __len__(self):
        return len(self._items)


pages = Stack()
for page in ("home", "products", "cart"):
    pages.push(page)
print("Back from", pages.pop(), "to", pages.peek())
print("Pages left:", len(pages))
