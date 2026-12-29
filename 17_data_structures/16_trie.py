"""Trie: store words letter by letter and complete prefixes."""


class Trie:
    END = "*"

    def __init__(self):
        self.root = {}

    def add(self, word):
        node = self.root
        for letter in word:
            node = node.setdefault(letter, {})
        node[self.END] = True

    def complete(self, prefix):
        node = self.root
        for letter in prefix:
            if letter not in node:
                return []
            node = node[letter]
        return sorted(self._words(node, prefix))

    def _words(self, node, word):
        for letter, child in node.items():
            if letter == self.END:
                yield word
            else:
                yield from self._words(child, word + letter)


trie = Trie()
for word in ("radar", "radio", "radius", "range", "signal"):
    trie.add(word)
print(trie.complete("rad"))
print(trie.complete("x"))
