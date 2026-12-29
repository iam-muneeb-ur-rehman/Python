"""Different classes, one way to use them."""

import math


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height

    def area(self):
        return self.width * self.height


for shape in (Circle(2), Rectangle(3, 4)):
    print(f"{type(shape).__name__}: {shape.area():.2f}")
