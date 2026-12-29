"""Distance of an object from the delay of its echo."""

LIGHT = 299_792_458


def distance_m(delay_us):
    return LIGHT * delay_us * 1e-6 / 2  # there and back


for delay in (1, 10, 66.7):
    print(f"{delay} us -> {distance_m(delay) / 1000:.2f} km")

print(f"A 1 MHz bandwidth separates objects {LIGHT / (2 * 1e6):.0f} m apart")
