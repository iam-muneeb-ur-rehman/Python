"""Ticket price from age, day and student status."""


def price(age, day, student=False):
    if age < 3:
        return 0
    base = 300 if age < 12 or age >= 60 else 600
    if day in ("Saturday", "Sunday"):
        base += 100
    if student:
        base -= 50
    return base


print("Toddler, Monday:  ", price(2, "Monday"))
print("Child, Sunday:    ", price(10, "Sunday"))
print("Adult, Saturday:  ", price(30, "Saturday"))
print("Student, Tuesday: ", price(20, "Tuesday", student=True))
