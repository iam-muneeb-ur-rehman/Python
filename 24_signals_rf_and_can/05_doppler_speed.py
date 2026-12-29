"""Speed of a car from its Doppler shift."""

LIGHT = 299_792_458
RADAR_HZ = 24.125e9


def shift_hz(kmh):
    return 2 * kmh / 3.6 * RADAR_HZ / LIGHT


def speed_kmh(shift):
    return shift * LIGHT / (2 * RADAR_HZ) * 3.6


print(f"Shift at 100 km/h: {shift_hz(100):.0f} Hz")
print(f"Speed for 5000 Hz: {speed_kmh(5000):.1f} km/h")
