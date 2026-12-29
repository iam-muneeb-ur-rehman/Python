"""Generate safe random passwords and tokens."""

import secrets
import string

GROUPS = (string.ascii_lowercase, string.ascii_uppercase, string.digits, "!@#%&*?")


def make_password(length=16):
    characters = [secrets.choice(group) for group in GROUPS]  # at least one of each kind
    characters += [secrets.choice("".join(GROUPS)) for _ in range(length - len(GROUPS))]
    secrets.SystemRandom().shuffle(characters)
    return "".join(characters)


print(make_password())
print(secrets.token_hex(16))
