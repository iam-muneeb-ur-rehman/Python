"""Convert Celsius to Fahrenheit and back."""


def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


for c in (-10, 0, 25, 37, 100):
    print(f"{c:>4} C = {to_fahrenheit(c):>6.1f} F")
print(f"98.6 F = {to_celsius(98.6):.1f} C")
