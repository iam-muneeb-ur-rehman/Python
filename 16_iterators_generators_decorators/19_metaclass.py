"""A metaclass checks every class when it is created."""


class RequireDocs(type):
    def __new__(mcs, name, bases, body):
        if not body.get("__doc__"):
            raise TypeError(f"class {name} needs a docstring")
        return super().__new__(mcs, name, bases, body)


class Documented(metaclass=RequireDocs):
    """Base class."""


class Radar(Documented):
    """Finds targets."""


print("created", Radar.__name__)
try:
    class Silent(Documented):
        pass
except TypeError as error:
    print("TypeError:", error)
