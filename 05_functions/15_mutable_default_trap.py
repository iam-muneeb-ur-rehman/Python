"""Why a list should not be a default value."""


def add_wrong(item, basket=[]):
    basket.append(item)
    return basket


def add_right(item, basket=None):
    basket = [] if basket is None else basket
    basket.append(item)
    return basket


add_wrong("apple")
print("Shared list:", add_wrong("mango"))  # the apple is still there

add_right("apple")
print("Fresh list: ", add_right("mango"))
