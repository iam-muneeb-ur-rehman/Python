"""Run a function in a second thread."""

import threading
import time


def brew():
    time.sleep(0.1)
    print("coffee is ready")


worker = threading.Thread(target=brew)
worker.start()
print("reading the news")
worker.join()
print("done")
