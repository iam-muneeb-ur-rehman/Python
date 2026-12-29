"""Handle different errors in different ways."""

data = {"age": "25", "height": "tall"}

for key in ("age", "height", "weight"):
    try:
        print(key, "=", int(data[key]))
    except ValueError as error:
        print(key, "is not a number:", error)
    except KeyError:
        print(key, "is missing")
