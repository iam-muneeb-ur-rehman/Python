"""Raise an error when the input makes no sense."""


def set_speed(speed):
    if not isinstance(speed, (int, float)):
        raise TypeError("speed must be a number")
    if speed < 0:
        raise ValueError(f"speed cannot be negative: {speed}")
    return f"speed set to {speed}"


for value in (60, -5, "fast"):
    try:
        print(set_speed(value))
    except (TypeError, ValueError) as error:
        print(type(error).__name__, "-", error)
