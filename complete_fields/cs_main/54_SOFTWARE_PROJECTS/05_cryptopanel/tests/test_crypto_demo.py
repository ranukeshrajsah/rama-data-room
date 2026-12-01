import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import crypto_demo as cd


class TestHashing(unittest.TestCase):
    def test_sha256_known_vector(self):
        # FIPS 180-4 example: SHA-256("abc")
        self.assertEqual(
            cd.sha256_hex(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_sha256_file(self):
        import tempfile

        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b"abc")
            path = f.name
        try:
            self.assertEqual(cd.sha256_file(path), cd.sha256_hex(b"abc"))
        finally:
            os.unlink(path)


class TestHMAC(unittest.TestCase):
    def test_roundtrip(self):
        tag = cd.hmac_sha256(b"key", b"message")
        self.assertTrue(cd.verify_hmac(b"key", b"message", tag))
        self.assertFalse(cd.verify_hmac(b"key", b"other", tag))
        self.assertFalse(cd.verify_hmac(b"wrong", b"message", tag))


class TestXORDemo(unittest.TestCase):
    def test_symmetric(self):
        ct = cd.xor_crypt(b"hello world", b"k")
        self.assertNotEqual(ct, b"hello world")
        self.assertEqual(cd.xor_crypt(ct, b"k"), b"hello world")

    def test_empty_key_rejected(self):
        with self.assertRaises(ValueError):
            cd.xor_crypt(b"x", b"")

    def test_known_plaintext_trivial(self):
        # Demonstrates the weakness: XOR with 0x00 key = identity
        self.assertEqual(cd.xor_crypt(b"data", b"\x00"), b"data")


class TestPrimality(unittest.TestCase):
    def test_small(self):
        primes = [2, 3, 5, 7, 11, 97, 7919]
        composites = [0, 1, 4, 91, 561, 1105]
        for p in primes:
            self.assertTrue(cd.is_prime(p), p)
        for c in composites:
            self.assertFalse(cd.is_prime(c), c)

    def test_carmichael(self):
        self.assertFalse(cd.is_prime(561))   # Carmichael number
        self.assertFalse(cd.is_prime(41041))


class TestModInverse(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(cd.mod_inverse(3, 11), 4)   # 3*4=12=1 mod 11
        with self.assertRaises(ValueError):
            cd.mod_inverse(2, 4)


class TestBase64(unittest.TestCase):
    def test_roundtrip(self):
        self.assertEqual(cd.b64_decode(cd.b64_encode(b"\x00\xffhi")), b"\x00\xffhi")


if __name__ == "__main__":
    unittest.main()
