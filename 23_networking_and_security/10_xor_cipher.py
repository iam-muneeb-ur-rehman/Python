"""XOR twice with the same key to get the message back."""

from itertools import cycle


def xor(data, key):
    return bytes(a ^ b for a, b in zip(data, cycle(key)))


secret = xor(b"speed limit 80", b"key")
print(secret.hex())
print(xor(secret, b"key").decode())
