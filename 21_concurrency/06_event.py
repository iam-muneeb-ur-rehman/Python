"""Make threads wait for a signal."""

import time
from threading import Event, Thread

green_light = Event()


def car(number):
    green_light.wait()
    print(f"car {number} drives")


cars = [Thread(target=car, args=(n,)) for n in (1, 2)]
for thread in cars:
    thread.start()

print("red light")
time.sleep(0.1)
print("green light")
green_light.set()

for thread in cars:
    thread.join()
