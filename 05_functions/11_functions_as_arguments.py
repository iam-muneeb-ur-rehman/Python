"""Pass one function to another."""


def apply_twice(function, value):
    return function(function(value))


def double(x):
    return x * 2


print(apply_twice(double, 5))
print(apply_twice(lambda text: text + "!", "Wow"))
