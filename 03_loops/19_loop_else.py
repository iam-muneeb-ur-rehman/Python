"""The else block runs only when the loop was not broken."""

for target in (30, 99):
    for n in (10, 20, 30):
        if n == target:
            print(target, "found")
            break
    else:
        print(target, "not found")
