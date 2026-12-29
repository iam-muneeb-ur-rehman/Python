"""Register classes automatically with a decorator."""

PLUGINS = {}


def plugin(name):
    def register(cls):
        PLUGINS[name] = cls
        return cls

    return register


@plugin("upper")
class UpperCase:
    def run(self, text):
        return text.upper()


@plugin("reverse")
class Reverse:
    def run(self, text):
        return text[::-1]


for name, cls in PLUGINS.items():
    print(name, "->", cls().run("signal data"))
