"""Bloom filter: a tiny set that is sometimes wrong about yes, never about no."""

import hashlib


class BloomFilter:
    def __init__(self, bits=256, hashes=3):
        self.bits, self.hashes, self.field = bits, hashes, 0

    def _positions(self, item):
        for seed in range(self.hashes):
            digest = hashlib.sha256(f"{seed}:{item}".encode()).digest()
            yield int.from_bytes(digest[:4], "big") % self.bits

    def add(self, item):
        for position in self._positions(item):
            self.field |= 1 << position

    def might_contain(self, item):
        return all(self.field >> position & 1 for position in self._positions(item))


seen = BloomFilter()
for address in ("10.0.0.1", "10.0.0.2"):
    seen.add(address)
print(seen.might_contain("10.0.0.1"), seen.might_contain("10.0.0.99"))
