"""Let a function decide each replacement."""

import re


def double(match):
    return str(int(match.group()) * 2)


print(re.sub(r"\d+", double, "3 apples and 10 mangoes"))
print(re.sub(r"(\w+) (\w+)", r"\2 \1", "hello world"))
