"""Create variables of different types and inspect them."""

name = "Ayesha"
age = 21
height = 1.65
is_student = True

for value in (name, age, height, is_student, None):
    print(f"{value!r:>10}  ->  {type(value).__name__}")
