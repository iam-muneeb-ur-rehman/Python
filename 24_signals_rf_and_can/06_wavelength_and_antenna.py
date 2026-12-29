"""Wavelength and the length of a simple dipole antenna."""

LIGHT = 299_792_458

for name, mhz in (("FM radio", 100), ("GPS", 1575.42), ("Wi-Fi", 2437)):
    wavelength_cm = LIGHT / (mhz * 1e6) * 100
    dipole_cm = wavelength_cm / 2 * 0.95  # real wires are about 5% shorter
    print(f"{name:<9}{mhz:>8} MHz: wavelength {wavelength_cm:6.1f} cm, dipole {dipole_cm:6.1f} cm")
