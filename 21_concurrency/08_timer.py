"""Run a function later, or cancel it."""

import time
from threading import Timer

alarm = Timer(0.1, print, args=("wake up!",))
cancelled = Timer(0.1, print, args=("never printed",))

alarm.start()
cancelled.start()
cancelled.cancel()
print("sleeping")
time.sleep(0.2)
