"""Check and tidy Pakistani mobile numbers."""

import re


def tidy(number):
    digits = re.sub(r"[\s()-]", "", number)
    match = re.fullmatch(r"(?:\+92|0092|0)(3\d{2})(\d{7})", digits)
    return f"+92 {match[1]} {match[2]}" if match else "not valid"


for number in ("0300-1234567", "+92 300 1234567", "12345"):
    print(number, "->", tidy(number))
