"""A process runs in its own memory."""

import os
from multiprocessing import Process, Queue


def work(queue):
    queue.put((os.getpid(), sum(range(1000))))


if __name__ == "__main__":
    queue = Queue()
    process = Process(target=work, args=(queue,))
    process.start()
    child_id, result = queue.get()
    process.join()
    print("different process:", child_id != os.getpid())
    print("result:", result)
