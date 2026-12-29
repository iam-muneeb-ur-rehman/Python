"""Threads help when the work is mostly waiting."""

import time
from threading import Thread


def download(name):
    time.sleep(0.2)  # stands for a slow network


start = time.perf_counter()
for name in "abc":
    download(name)
print(f"one by one: {time.perf_counter() - start:.1f} s")

start = time.perf_counter()
threads = [Thread(target=download, args=(name,)) for name in "abc"]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print(f"threads:    {time.perf_counter() - start:.1f} s")
