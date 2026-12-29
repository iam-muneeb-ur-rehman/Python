"""Store passwords as salted hashes, never as text."""

import hashlib
import hmac
import os


def hash_password(password, salt=None):
    salt = salt or os.urandom(16)
    return salt, hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200_000)


def is_correct(password, salt, stored):
    return hmac.compare_digest(hash_password(password, salt)[1], stored)


salt, stored = hash_password("correct horse")
print("right password:", is_correct("correct horse", salt, stored))
print("wrong password:", is_correct("battery staple", salt, stored))
