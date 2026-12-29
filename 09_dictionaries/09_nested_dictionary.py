"""Read and change nested dictionaries."""

students = {
    "S1": {"name": "Ali", "marks": {"maths": 80, "physics": 74}},
    "S2": {"name": "Sara", "marks": {"maths": 92, "physics": 88}},
}
students["S1"]["marks"]["physics"] = 77

for roll, student in students.items():
    average = sum(student["marks"].values()) / len(student["marks"])
    print(roll, student["name"], average)
