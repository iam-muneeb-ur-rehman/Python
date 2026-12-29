"""Local, global and nonlocal names."""

counter = 0


def count_up():
    global counter
    counter += 1


def outer():
    message = "set in outer"

    def inner():
        nonlocal message
        message = "changed by inner"

    inner()
    return message


count_up()
count_up()
print(counter)
print(outer())
