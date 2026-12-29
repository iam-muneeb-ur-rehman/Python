"""Protect an attribute with a property."""


class Thermostat:
    def __init__(self, celsius):
        self.celsius = celsius  # goes through the setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32


room = Thermostat(25)
print(room.celsius, room.fahrenheit)
try:
    room.celsius = -300
except ValueError as error:
    print("Error:", error)
