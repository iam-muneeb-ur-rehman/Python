"""Split text into dictionary words."""

from functools import lru_cache

WORDS = {"machine", "learning", "learn", "in", "a", "car"}


@lru_cache(maxsize=None)
def split(text):
    if not text:
        return ()
    for size in range(1, len(text) + 1):
        if text[:size] in WORDS:
            rest = split(text[size:])
            if rest is not None:
                return (text[:size], *rest)
    return None


print(split("machinelearninginacar"))
print(split("machinex"))
