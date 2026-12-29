"""Fingerprints of text with three hash functions."""

import hashlib

for name in ("md5", "sha1", "sha256"):  # md5 and sha1 are too weak for security
    print(f"{name:<7}{hashlib.new(name, b'python').hexdigest()}")

same = hashlib.sha256(b"python").digest() == hashlib.sha256(b"Python").digest()
print("One capital letter keeps the hash:", same)
