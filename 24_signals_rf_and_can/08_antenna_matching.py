"""VSWR, return loss and reflected power of an antenna."""

import math


def matching(load, line=50):
    reflection = abs((load - line) / (load + line))
    vswr = (1 + reflection) / (1 - reflection)
    return_loss = -20 * math.log10(reflection)
    return vswr, return_loss, reflection ** 2


for load in (75, 100, 50 + 25j):
    vswr, return_loss, reflected = matching(load)
    print(f"{load} ohm: VSWR {vswr:.2f}, return loss {return_loss:.1f} dB, {reflected:.1%} reflected")
