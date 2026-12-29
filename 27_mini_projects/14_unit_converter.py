"""Convert length, weight and temperature."""

FACTORS = [
    {"m": 1, "km": 1000, "cm": 0.01, "mile": 1609.344, "ft": 0.3048},
    {"kg": 1, "g": 0.001, "lb": 0.45359237},
]


def convert(value, source, target):
    if (source, target) == ("C", "F"):
        return value * 9 / 5 + 32
    if (source, target) == ("F", "C"):
        return (value - 32) * 5 / 9
    for units in FACTORS:
        if source in units and target in units:
            return value * units[source] / units[target]
    raise ValueError(f"cannot convert {source} to {target}")


for value, source, target in ((10, "km", "mile"), (6, "ft", "cm"), (150, "lb", "kg"), (37, "C", "F")):
    print(f"{value} {source} = {convert(value, source, target):.2f} {target}")
