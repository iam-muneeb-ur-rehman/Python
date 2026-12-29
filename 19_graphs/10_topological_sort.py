"""Order tasks so that each one comes after what it needs."""

from collections import deque

NEEDS = {"cook": {"shop"}, "shop": {"list"}, "eat": {"cook", "table"}, "table": set(), "list": set()}


def topological_sort(needs):
    remaining = {task: set(before) for task, before in needs.items()}
    ready = deque(sorted(task for task, before in remaining.items() if not before))
    order = []
    while ready:
        done = ready.popleft()
        order.append(done)
        for task, before in remaining.items():
            if done in before:
                before.remove(done)
                if not before:
                    ready.append(task)
    if len(order) < len(needs):
        raise ValueError("the tasks wait for each other in a circle")
    return order


print(" -> ".join(topological_sort(NEEDS)))
