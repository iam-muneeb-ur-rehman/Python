"""Bitwise operators shown in binary."""

a, b = 0b1100, 0b1010

print(f"a      = {a:04b}")
print(f"b      = {b:04b}")
print(f"a & b  = {a & b:04b}")
print(f"a | b  = {a | b:04b}")
print(f"a ^ b  = {a ^ b:04b}")
print(f"a << 1 = {a << 1:05b}")
print(f"a >> 1 = {a >> 1:04b}")
