"""match-case can look inside data."""


def describe(data):
    match data:
        case {"type": "circle", "radius": r}:
            return f"circle with radius {r}"
        case {"type": "rectangle", "size": [w, h]} if w == h:
            return f"square with side {w}"
        case {"type": "rectangle", "size": [w, h]}:
            return f"rectangle {w} x {h}"
        case [first, *rest]:
            return f"list starting with {first} and {len(rest)} more"
        case str() | int():
            return "simple value"
        case _:
            return "unknown"


print(describe({"type": "circle", "radius": 3}))
print(describe({"type": "rectangle", "size": [4, 4]}))
print(describe({"type": "rectangle", "size": [4, 2]}))
print(describe([1, 2, 3]))
print(describe("hi"), "|", describe(None))
