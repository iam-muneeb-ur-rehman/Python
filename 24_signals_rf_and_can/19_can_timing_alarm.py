"""Notice extra CAN messages by their timing."""

from statistics import mean, stdev


def learn(times):
    gaps = [b - a for a, b in zip(times, times[1:])]
    return mean(gaps), stdev(gaps)


def alarms(times, normal, spread, limit=4):
    return [b for a, b in zip(times, times[1:]) if abs(b - a - normal) > limit * spread]


# one message about every 10 ms
normal_traffic = [0.0, 10.1, 20.0, 29.9, 40.1, 50.0, 59.9, 70.1, 80.0]
normal, spread = learn(normal_traffic)
print(f"learned gap: {normal:.1f} ms, spread {spread:.2f} ms")

traffic = [0.0, 10.0, 20.1, 23.5, 30.0, 40.1]  # the message at 23.5 ms is extra
print("unusual gaps before:", alarms(traffic, normal, spread))
