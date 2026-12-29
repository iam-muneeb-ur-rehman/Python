"""Token bucket: allow short bursts, limit the long run."""

import time


class TokenBucket:
    def __init__(self, capacity, per_second):
        self.capacity, self.per_second = capacity, per_second
        self.tokens, self.last = capacity, time.monotonic()

    def allow(self):
        now = time.monotonic()
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.per_second)
        self.last = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False


bucket = TokenBucket(capacity=3, per_second=10)
print([bucket.allow() for _ in range(5)])
time.sleep(0.25)
print([bucket.allow() for _ in range(3)])
