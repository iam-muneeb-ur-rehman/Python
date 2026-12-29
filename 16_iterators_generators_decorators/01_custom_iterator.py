"""An iterator class with __iter__ and __next__."""


class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


print(list(Countdown(5)))

numbers = iter([10, 20])
print(next(numbers), next(numbers), next(numbers, "empty"))
