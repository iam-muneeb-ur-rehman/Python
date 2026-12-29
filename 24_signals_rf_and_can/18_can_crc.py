"""The 15-bit checksum that protects every CAN frame."""


def crc15(bits):
    crc = 0
    for bit in bits:
        flip = int(bit) ^ (crc >> 14)
        crc = (crc << 1) & 0x7FFF
        if flip:
            crc ^= 0x4599
    return crc


frame = "0" + "00110100100" + "000" + "0001" + "10100101"  # start, id, flags, length, data
print(f"CRC: {crc15(frame):015b} (0x{crc15(frame):04X})")

damaged = frame[:20] + ("1" if frame[20] == "0" else "0") + frame[21:]
print("Damage noticed:", crc15(damaged) != crc15(frame))
