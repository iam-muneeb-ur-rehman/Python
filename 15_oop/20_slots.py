"""__slots__ saves memory and blocks misspelled attributes."""


class Pixel:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y


pixel = Pixel(1, 2)
print(pixel.x, pixel.y, hasattr(pixel, "__dict__"))
try:
    pixel.colour = "red"
except AttributeError as error:
    print("AttributeError:", error)
