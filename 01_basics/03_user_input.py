"""Read a name and a birth year from the keyboard."""

from datetime import date

name = input("Your name: ")
year = int(input("Birth year: "))
print(f"Hi {name}, you turn {date.today().year - year} this year.")
