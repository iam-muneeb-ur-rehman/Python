"""URL shortener with short base-62 codes."""

from string import ascii_letters, digits

ALPHABET = digits + ascii_letters
START = 10_000  # so that the first codes already have three letters


class Shortener:
    def __init__(self):
        self.links = []

    def shorten(self, link):
        if link not in self.links:
            self.links.append(link)
        number, code = START + self.links.index(link), ""
        while number:
            number, position = divmod(number, 62)
            code = ALPHABET[position] + code
        return code

    def open(self, code):
        number = 0
        for letter in code:
            number = number * 62 + ALPHABET.index(letter)
        return self.links[number - START]


short = Shortener()
code = short.shorten("https://example.com/a/very/long/address")
print(code, short.shorten("https://example.org"))
print("Same link, same code:", short.shorten("https://example.com/a/very/long/address") == code)
print(short.open(code))
