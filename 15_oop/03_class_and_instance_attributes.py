"""Attributes shared by the class and owned by one object."""


class Car:
    wheels = 4  # shared by all cars
    count = 0

    def __init__(self, brand):
        self.brand = brand  # belongs to one car
        Car.count += 1


a, b = Car("Toyota"), Car("Suzuki")
a.wheels = 3  # creates an attribute on a only

print(a.brand, a.wheels, "|", b.brand, b.wheels)
print("Cars built:", Car.count)
