"""Cash machine: pay with the largest notes that are left."""


def pay_out(amount, notes):
    """notes maps each value to how many are left."""
    result = {}
    for value in sorted(notes, reverse=True):
        count = min(amount // value, notes[value])
        if count:
            result[value] = count
            amount -= value * count
    if amount:
        return None
    for value, count in result.items():
        notes[value] -= count
    return result


notes = {5000: 2, 1000: 5, 500: 4, 100: 10}
for amount in (12_600, 4300, 50):
    print(amount, "->", pay_out(amount, notes) or "cannot pay this amount")
print("left:", notes)
