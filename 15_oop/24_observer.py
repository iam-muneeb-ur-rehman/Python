"""Observer: tell every listener when something happens."""


class Event:
    def __init__(self):
        self._listeners = []

    def subscribe(self, listener):
        self._listeners.append(listener)

    def emit(self, *data):
        for listener in self._listeners:
            listener(*data)


target_found = Event()
history = []
target_found.subscribe(lambda name, km: print(f"ALERT {name} at {km} km"))
target_found.subscribe(lambda name, km: history.append(name))

target_found.emit("drone", 4)
target_found.emit("boat", 12)
print(history)
