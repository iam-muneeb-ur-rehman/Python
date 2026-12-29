"""Send values into a running generator."""


def running_average():
    total, count, average = 0, 0, None
    while True:
        value = yield average
        total += value
        count += 1
        average = total / count


averager = running_average()
next(averager)  # run to the first yield
for value in (10, 30, 5):
    print(value, "->", averager.send(value))
