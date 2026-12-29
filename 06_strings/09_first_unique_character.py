"""First character that appears only once."""


def first_unique(text):
    for ch in text:
        if text.count(ch) == 1:
            return ch
    return None


for text in ("swiss", "level", "aabb"):
    print(text, "->", first_unique(text))
