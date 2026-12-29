"""Profit or loss, with the percentage."""

for cost, sale in ((500, 650), (800, 720), (300, 300)):
    difference = sale - cost
    percent = abs(difference) / cost * 100
    if difference > 0:
        print(f"Profit of {difference} ({percent:.1f}%)")
    elif difference < 0:
        print(f"Loss of {-difference} ({percent:.1f}%)")
    else:
        print("No profit, no loss")
