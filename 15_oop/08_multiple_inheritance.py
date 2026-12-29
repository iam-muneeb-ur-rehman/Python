"""Combine two parents; their order decides who answers first."""


class Swimmer:
    def move(self):
        return "swims"


class Flyer:
    def move(self):
        return "flies"


class Duck(Swimmer, Flyer):
    def all_moves(self):
        return [parent.move(self) for parent in (Swimmer, Flyer)]


duck = Duck()
print(duck.move())
print(duck.all_moves())
