"""Six-digit login codes, as authenticator apps make them (RFC 6238)."""

import hashlib
import hmac
import struct
import time


def one_time_code(secret, moment, period=30):
    counter = int(moment // period)
    digest = hmac.new(secret, struct.pack(">Q", counter), hashlib.sha1).digest()
    start = digest[-1] & 15
    number = struct.unpack(">I", digest[start:start + 4])[0] & 0x7FFFFFFF
    return f"{number % 1_000_000:06}"


secret = b"12345678901234567890"  # the test key from the standard
print("At second 59:", one_time_code(secret, 59), "(the standard says 287082)")
print("Right now:   ", one_time_code(secret, time.time()))
