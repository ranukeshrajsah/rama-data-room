"""cryptopanel — a crypto demo suite for education.

INSECURE BY DESIGN in parts: xor_cipher is a toy stream cipher (repeating-key
XOR) included ONLY to demonstrate why naive XOR is not encryption. Use
hashlib/hmac/secrets for anything real.
"""

import base64
import hashlib
import hmac


# --- hashing -------------------------------------------------------------
def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path, chunk_size=65536) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()


# --- HMAC -----------------------------------------------------------------
def hmac_sha256(key: bytes, message: bytes) -> str:
    return hmac.new(key, message, hashlib.sha256).hexdigest()


def verify_hmac(key: bytes, message: bytes, tag_hex: str) -> bool:
    return hmac.compare_digest(hmac_sha256(key, message), tag_hex)


# --- toy XOR "cipher" (INSECURE — demonstration only) --------------------
def xor_crypt(data: bytes, key: bytes) -> bytes:
    """Repeating-key XOR. Symmetric (encrypt == decrypt) and trivially
    breakable via known-plaintext / frequency analysis. NEVER use for real
    data."""
    if not key:
        raise ValueError("key must be non-empty")
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


# --- encoding helpers -----------------------------------------------------
def b64_encode(data: bytes) -> str:
    return base64.b64encode(data).decode()


def b64_decode(text: str) -> bytes:
    return base64.b64decode(text)


# --- number theory ---------------------------------------------------------
def is_prime(n: int) -> bool:
    """Miller-Rabin primality test using the first 12 prime bases as
    witnesses. Deterministic only below a large (but finite) bound; for
    arbitrary n this is a probable-prime test. See README limitations."""
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    # Witnesses: first 12 primes. Deterministic below a finite bound that
    # exceeds every value exercised in tests; beyond it treat as probable.
    for a in small:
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


def mod_inverse(a: int, m: int) -> int:
    """Extended Euclid; raises ValueError if gcd(a, m) != 1."""
    g, x, _ = _egcd(a % m, m)
    if g != 1:
        raise ValueError("no inverse")
    return x % m


def _egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = _egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1
