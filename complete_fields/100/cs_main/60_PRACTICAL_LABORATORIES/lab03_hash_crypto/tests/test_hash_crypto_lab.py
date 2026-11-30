import sys
import os
import hashlib
import hmac

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hash_crypto_lab import sha256_hex, hmac_sha256, xor_cipher, is_prime


def test_sha256_known_vector():
    assert sha256_hex(b"") == (
        "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    )
    assert sha256_hex(b"abc") == hashlib.sha256(b"abc").hexdigest()


def test_hmac_sha256():
    expected = hmac.new(b"secret", b"msg", hashlib.sha256).hexdigest()
    assert hmac_sha256(b"secret", b"msg") == expected
    # different key -> different mac
    assert hmac_sha256(b"other", b"msg") != hmac_sha256(b"secret", b"msg")


def test_xor_cipher_roundtrip():
    data = b"attack at dawn"
    key = b"KEY"
    ct = xor_cipher(data, key)
    assert ct != data
    assert xor_cipher(ct, key) == data
    # key longer than data still works; empty key raises
    assert xor_cipher(b"hi", b"LONGKEY") == xor_cipher(b"hi", b"LONGKEY")
    try:
        xor_cipher(b"hi", b"")
    except AssertionError:
        pass
    else:
        raise AssertionError("empty key should be rejected")


def test_is_prime():
    assert is_prime(2)
    assert is_prime(104729)
    assert not is_prime(104728)
    assert not is_prime(0)
    assert not is_prime(1)
    assert not is_prime(-7)
    assert not is_prime(97 * 89)
