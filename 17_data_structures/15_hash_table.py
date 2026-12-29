"""Hash table that keeps colliding keys in the same bucket."""


class HashTable:
    def __init__(self, size=8):
        self.buckets = [[] for _ in range(size)]

    def _bucket(self, key):
        return self.buckets[hash(key) % len(self.buckets)]

    def set(self, key, value):
        bucket = self._bucket(key)
        for i, (existing, _) in enumerate(bucket):
            if existing == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key, default=None):
        for existing, value in self._bucket(key):
            if existing == key:
                return value
        return default


table = HashTable(size=3)  # small on purpose, to force collisions
for number, word in enumerate(("zero", "one", "two", "three", "four")):
    table.set(number, word)
table.set(4, "FOUR")

print(table.get(4), table.get(3), table.get(99, "missing"))
print(table.buckets)
