"""Check whether someone is old enough to vote."""

age = int(input("Your age: "))

if age < 0:
    print("Age cannot be negative.")
elif age >= 18:
    print("You can vote.")
else:
    print(f"You can vote in {18 - age} year(s).")
