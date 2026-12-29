"""Decimal to binary by repeated division."""


def to_binary(n):
    if n == 0:
        return "0"
    bits = ""
    while n > 0:
        bits = str(n % 2) + bits
        n //= 2
    return bits


for n in (0, 10, 255):
    print(n, to_binary(n), bin(n)[2:])
