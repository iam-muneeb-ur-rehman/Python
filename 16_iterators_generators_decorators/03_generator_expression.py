"""Generator expressions use almost no memory."""

import sys

as_list = [n * n for n in range(100_000)]
as_generator = (n * n for n in range(100_000))

print("list:     ", sys.getsizeof(as_list), "bytes")
print("generator:", sys.getsizeof(as_generator), "bytes")
print("same sum: ", sum(as_generator) == sum(as_list))
