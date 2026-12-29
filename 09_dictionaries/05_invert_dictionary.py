"""Swap keys and values, including repeated values."""

capitals = {"Pakistan": "Islamabad", "Japan": "Tokyo"}
print({city: country for country, city in capitals.items()})

grades = {"Ali": "B", "Sara": "A", "Omar": "B"}
by_grade = {}
for name, grade in grades.items():
    by_grade.setdefault(grade, []).append(name)
print(by_grade)
