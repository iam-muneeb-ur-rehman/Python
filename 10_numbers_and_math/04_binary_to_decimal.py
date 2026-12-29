"""Binary to decimal, digit by digit."""


def to_decimal(bits):
    value = 0
    for bit in bits:
        value = value * 2 + int(bit)
    return value


for bits in ("1010", "11111111"):
    print(bits, to_decimal(bits), int(bits, 2))
