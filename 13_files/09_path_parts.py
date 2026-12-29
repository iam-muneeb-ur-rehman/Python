"""Take a path apart with pathlib."""

from pathlib import PurePosixPath

path = PurePosixPath("/home/ali/data/report.final.csv")

print("name:  ", path.name)
print("stem:  ", path.stem)
print("suffix:", path.suffix)
print("parent:", path.parent)
print("parts: ", path.parts)
print("new:   ", path.with_suffix(".json"))
