"""Undo run-length encoding."""

import re


def decode(code):
    return "".join(ch * int(count) for count, ch in re.findall(r"(\d+)(\D)", code))


print(decode("3a2b1c"))
print(decode("12*3-"))
