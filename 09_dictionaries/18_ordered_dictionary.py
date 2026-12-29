"""OrderedDict can move keys and pop from either end."""

from collections import OrderedDict

queue = OrderedDict(a=1, b=2, c=3)
queue.move_to_end("a")

print(list(queue))
print(queue.popitem(last=False))
