"""A Protocol describes what an object must be able to do."""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str: ...


class Square:
    def draw(self) -> str:
        return "[]"


class Number:
    value = 5


def render(item: Drawable) -> None:
    print(item.draw())


render(Square())
print(isinstance(Square(), Drawable), isinstance(Number(), Drawable))
