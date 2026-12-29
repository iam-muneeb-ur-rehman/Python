"""NumPy against a normal loop."""

from time import perf_counter

import numpy as np

numbers = np.arange(1_000_000, dtype=float)

start = perf_counter()
by_loop = sum(x * x for x in numbers.tolist())
loop_ms = (perf_counter() - start) * 1000

start = perf_counter()
by_numpy = np.dot(numbers, numbers)
numpy_ms = (perf_counter() - start) * 1000

print("same result:", np.isclose(by_loop, by_numpy))
print(f"loop {loop_ms:.1f} ms, NumPy {numpy_ms:.1f} ms")
