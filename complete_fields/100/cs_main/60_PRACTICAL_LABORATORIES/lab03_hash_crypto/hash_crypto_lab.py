"""Lab 3: hash & crypto lab — SHA-256, HMAC, primality, XOR demo.

Demonstrates real primitives via hashlib/hmac and toy constructions for
contrast. NOT for production secrets — see security notes in README.
"""

import hashlib
import hmac
import os


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def hmac_sha256(key: bytes, msg: bytes) -> str:
    return hmac.new(key, msg, hashlib.sha256).hexdigest()


def xor_cipher(data: bytes, key: bytes) -> bytes:
    """TOY repeating-key XOR — insecure demo only."""
    assert key, "key required"
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def demo():
    data = b"lab3 message"
    print("sha256:", sha256_hex(data))
    print("hmac  :", hmac_sha256(b"secret", data))
    ct = xor_cipher(b"attack at dawn", b"KEY")
    print("xor ct:", ct.hex(), "-> pt:", xor_cipher(ct, b"KEY"))
    print("is_prime(104729):", is_prime(104729), "| is_prime(104728):", is_prime(104728))


if __name__ == "__main__":
    demo()
