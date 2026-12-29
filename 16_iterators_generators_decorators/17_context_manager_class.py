"""A context manager that measures time."""

import time


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *error):
        self.seconds = time.perf_counter() - self.start


with Timer() as timer:
    total = sum(range(500_000))

print(f"{total} in {timer.seconds:.4f} s")
