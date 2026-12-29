"""Average marks and position of each student."""

marks = {"Ali": [70, 65, 80], "Sara": [90, 85, 95], "Omar": [60, 75, 72]}
averages = {name: sum(m) / len(m) for name, m in marks.items()}

for position, name in enumerate(sorted(averages, key=averages.get, reverse=True), start=1):
    print(f"{position}. {name:<5}{averages[name]:.1f}")
