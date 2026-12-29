"""deque: fast at both ends, and it can rotate."""

from collections import deque

items = deque([2, 3, 4], maxlen=5)
items.appendleft(1)
items.append(5)
print(items)

items.append(6)  # pushes the 1 out
print(items)

items.rotate(2)
print(list(items))
