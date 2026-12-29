"""Tell letters, digits, spaces and symbols apart."""

for ch in "aZ5 #":
    if ch.isupper():
        kind = "uppercase letter"
    elif ch.islower():
        kind = "lowercase letter"
    elif ch.isdigit():
        kind = "digit"
    elif ch.isspace():
        kind = "space"
    else:
        kind = "symbol"
    print(repr(ch), "->", kind)
