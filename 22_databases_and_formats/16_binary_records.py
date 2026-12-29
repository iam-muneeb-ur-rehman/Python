"""Pack values into bytes with struct."""

import struct

RECORD = struct.Struct("<HfB")  # 2-byte id, 4-byte float, 1-byte flag

data = b"".join(RECORD.pack(*row) for row in ((1, 21.5, 1), (2, 19.25, 0)))
print(len(data), "bytes:", data.hex(" "))

for sensor, value, ok in RECORD.iter_unpack(data):
    print(sensor, value, bool(ok))
