"""Look through several dictionaries as if they were one."""

from collections import ChainMap

defaults = {"colour": "blue", "user": "guest"}
environment = {"user": "admin"}
command_line = {"colour": "green"}

settings = ChainMap(command_line, environment, defaults)
print(settings["colour"], settings["user"])
