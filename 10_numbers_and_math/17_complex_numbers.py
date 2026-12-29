"""Complex numbers, magnitude and angle."""

import cmath
import math

z = 3 + 4j

print(z.real, z.imag, abs(z), z.conjugate())
print(z * (1 - 2j))

magnitude, angle = cmath.polar(z)
print(f"{magnitude:.1f} at {math.degrees(angle):.1f} degrees")
