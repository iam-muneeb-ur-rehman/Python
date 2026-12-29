"""Sign messages with HMAC, so that changes are noticed."""

import hashlib
import hmac

KEY = b"shared secret"


def sign(message):
    return hmac.new(KEY, message, hashlib.sha256).hexdigest()


message = b"pay 100 to Ali"
signature = sign(message)

print(signature[:16], "...")
print("original accepted:", hmac.compare_digest(sign(message), signature))
print("changed accepted: ", hmac.compare_digest(sign(b"pay 900 to Ali"), signature))
