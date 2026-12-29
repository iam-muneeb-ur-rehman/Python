"""Document a function and test the example in its docstring."""

import doctest


def area(width, height):
    """Return the area of a rectangle.

    >>> area(3, 4)
    12
    """
    return width * height


print(area.__name__, "-", area.__doc__.splitlines()[0])
print(doctest.testmod())
