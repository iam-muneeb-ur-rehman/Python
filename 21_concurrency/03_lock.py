"""Protect shared data with a lock."""

from threading import Lock, Thread

balance = 0
lock = Lock()


def deposit(times):
    global balance
    for _ in range(times):
        with lock:
            balance += 1


threads = [Thread(target=deposit, args=(50_000,)) for _ in range(4)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print(balance)
