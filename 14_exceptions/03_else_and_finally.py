"""else runs when nothing failed, finally runs always."""


def convert(text):
    try:
        number = int(text)
    except ValueError:
        print(f"{text!r}: not a number")
    else:
        print(f"{text!r}: converted to {number}")
    finally:
        print("  done")


convert("42")
convert("forty-two")
