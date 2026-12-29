"""An object you can call like a function."""


class RunningAverage:
    def __init__(self):
        self.values = []

    def __call__(self, value):
        self.values.append(value)
        return sum(self.values) / len(self.values)


average = RunningAverage()
for reading in (10, 20, 60):
    print(average(reading))
