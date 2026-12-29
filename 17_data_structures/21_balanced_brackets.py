"""Check brackets with a stack."""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text):
    stack = []
    for ch in text:
        if ch in PAIRS.values():
            stack.append(ch)
        elif ch in PAIRS and (not stack or stack.pop() != PAIRS[ch]):
            return False
    return not stack


for text in ("{[a + b] * (c)}", "(]", "((x)"):
    print(text, is_balanced(text))
