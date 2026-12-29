"""A class is a plan, an object is one thing built from it."""


class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says woof!"


first, second = Dog("Sheru", 3), Dog("Tommy", 5)
print(first.bark())
print(second.name, "is", second.age)
