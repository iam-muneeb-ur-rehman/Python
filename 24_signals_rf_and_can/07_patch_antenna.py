"""First size estimate for a rectangular patch antenna."""

import math

LIGHT = 299_792_458


def patch_size(frequency, permittivity, height):
    """Width and length in metres, from the transmission-line model."""
    width = LIGHT / (2 * frequency) * math.sqrt(2 / (permittivity + 1))
    effective = (permittivity + 1) / 2 + (permittivity - 1) / 2 / math.sqrt(1 + 12 * height / width)
    ratio = width / height
    extension = 0.412 * height * (effective + 0.3) * (ratio + 0.264)
    extension /= (effective - 0.258) * (ratio + 0.8)
    length = LIGHT / (2 * frequency * math.sqrt(effective)) - 2 * extension
    return width, length


for ghz in (2.4, 3.5, 5.8):
    width, length = patch_size(ghz * 1e9, permittivity=4.4, height=1.6e-3)
    print(f"{ghz} GHz on FR-4: {width * 1000:.1f} x {length * 1000:.1f} mm")
