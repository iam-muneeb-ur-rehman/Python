"""Move the Tower of Hanoi."""


def hanoi(disks, source="A", spare="B", target="C"):
    if disks == 0:
        return 0
    moves = hanoi(disks - 1, source, target, spare)
    print(f"disk {disks}: {source} -> {target}")
    return moves + 1 + hanoi(disks - 1, spare, source, target)


print("Moves:", hanoi(3))
