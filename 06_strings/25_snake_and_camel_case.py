"""Convert between snake_case and camelCase."""

import re


def to_camel(name):
    first, *rest = name.split("_")
    return first + "".join(word.capitalize() for word in rest)


def to_snake(name):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


print(to_camel("max_frame_length"))
print(to_snake("maxFrameLength"))
