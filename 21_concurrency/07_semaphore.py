"""Limit how many threads work at the same time."""

import time
from threading import Lock, Semaphore, Thread

parking = Semaphore(2)
lock = Lock()
inside = most = 0


def park():
    global inside, most
    with parking:
        with lock:
            inside += 1
            most = max(most, inside)
        time.sleep(0.05)
        with lock:
            inside -= 1


threads = [Thread(target=park) for _ in range(6)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print("Most cars at once:", most)
