"""Build an acronym."""


def acronym(phrase):
    return "".join(word[0] for word in phrase.replace("-", " ").split()).upper()


print(acronym("Controller Area Network"))
print(acronym("Random-access memory"))
