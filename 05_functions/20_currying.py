"""Take arguments one at a time."""


def curry(function, count):
    def take(*collected):
        if len(collected) >= count:
            return function(*collected)
        return lambda value: take(*collected, value)

    return take()


volume = curry(lambda width, height, depth: width * height * depth, 3)
print(volume(2)(3)(4))
