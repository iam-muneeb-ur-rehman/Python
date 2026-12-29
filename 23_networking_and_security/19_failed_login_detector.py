"""Find addresses with many failed logins in a short time."""

from collections import defaultdict, deque

LOG = [
    (0, "10.0.0.5", "fail"), (4, "10.0.0.9", "ok"), (5, "10.0.0.5", "fail"),
    (9, "10.0.0.5", "fail"), (12, "10.0.0.7", "fail"), (15, "10.0.0.5", "fail"),
    (300, "10.0.0.7", "fail"),
]


def suspicious(log, limit=3, window=60):
    recent, flagged = defaultdict(deque), set()
    for second, address, result in log:
        if result != "fail":
            continue
        times = recent[address]
        times.append(second)
        while second - times[0] > window:
            times.popleft()
        if len(times) >= limit:
            flagged.add(address)
    return flagged


print("Suspicious:", suspicious(LOG))
