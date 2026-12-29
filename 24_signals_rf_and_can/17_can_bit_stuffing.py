"""Add and remove CAN stuff bits (one after five equal bits)."""


def stuff(bits):
    result, run = "", 0
    for bit in bits:
        run = run + 1 if result and bit == result[-1] else 1
        result += bit
        if run == 5:
            result += "1" if bit == "0" else "0"
            run = 1
    return result


def unstuff(bits):
    result, previous, run, skip = "", "", 0, False
    for bit in bits:
        if skip:  # this is a stuff bit
            previous, run, skip = bit, 1, False
            continue
        run = run + 1 if bit == previous else 1
        result += bit
        previous = bit
        skip = run == 5
    return result


frame = "0000000011111100"
sent = stuff(frame)
print(frame, "->", sent)
print("Restored:", unstuff(sent) == frame)
