"""Build big objects from small ones."""


class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        return f"engine with {self.horsepower} hp started"


class Radio:
    def play(self, station):
        return f"playing {station}"


class Car:
    def __init__(self):
        self.engine = Engine(120)
        self.radio = Radio()

    def drive(self):
        return [self.engine.start(), self.radio.play("FM 101")]


print(*Car().drive(), sep="\n")
