"""Generate every balanced string of brackets."""


def generate(pairs, text="", opened=0, closed=0):
    if closed == pairs:
        return [text]
    result = []
    if opened < pairs:
        result += generate(pairs, text + "(", opened + 1, closed)
    if closed < opened:
        result += generate(pairs, text + ")", opened, closed + 1)
    return result


print(generate(3))
