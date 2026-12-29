"""One thread produces, another consumes, a queue connects them."""

from queue import Queue
from threading import Thread


def producer(queue):
    for n in range(1, 5):
        queue.put(f"frame {n}")
    queue.put(None)  # nothing more to come


def consumer(queue):
    while (item := queue.get()) is not None:
        print("processed", item)


queue = Queue(maxsize=2)
threads = [Thread(target=producer, args=(queue,)), Thread(target=consumer, args=(queue,))]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
