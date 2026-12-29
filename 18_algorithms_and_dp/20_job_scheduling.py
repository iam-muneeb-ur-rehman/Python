"""Choose jobs with deadlines for the most profit."""


def schedule(jobs):
    slots = {}
    for name, deadline, profit in sorted(jobs, key=lambda job: -job[2]):
        for day in range(deadline, 0, -1):
            if day not in slots:
                slots[day] = (name, profit)
                break
    return [slots[day] for day in sorted(slots)]


plan = schedule([("a", 2, 100), ("b", 1, 19), ("c", 2, 27), ("d", 1, 25), ("e", 3, 15)])
print(plan, "profit:", sum(profit for _, profit in plan))
