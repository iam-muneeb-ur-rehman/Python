"""A short countdown."""

import time

for seconds in range(3, 0, -1):
    print(seconds)
    time.sleep(0.2)  # use 1 for a real countdown
print("Go!")
