"""bloomfilter — probabilistic set membership data structure.

Space-efficient approximate membership: false positives possible,
no false negatives (for items added). Uses k independent hash functions
derived from two base hashes (double hashing).
"""

import hashlib
import math


def _hashes(item, k, m):
    """Yield k positions in [0, m) via double hashing."""
    if isinstance(item, str):
        item = item.encode()
    elif not isinstance(item, (bytes, bytearray)):
        item = str(item).encode()
    h1 = int.from_bytes(hashlib.sha256(b"h1" + item).digest()[:8], "big")
    h2 = int.from_bytes(hashlib.sha256(b"h2" + item).digest()[:8], "big")
    for i in range(k):
        yield (h1 + i * h2) % m


class BloomFilter:
    def __init__(self, expected_items, false_positive_rate=0.01):
        global _MOD
        # m = -n ln p / (ln2)^2 ; k = (m/n) ln2
        n = expected_items
        p = false_positive_rate
        m = math.ceil(-n * math.log(p) / (math.log(2) ** 2))
        k = max(1, round((m / n) * math.log(2)))
        self.m, self.k = m, k
        self.bits = bytearray((m + 7) // 8)

    def _positions(self, item):
        return list(_hashes(item, self.k, self.m))

    def add(self, item):
        for pos in self._positions(item):
            self.bits[pos // 8] |= 1 << (pos % 8)

    def __contains__(self, item):
        return all(
            self.bits[pos // 8] & (1 << (pos % 8))
            for pos in self._positions(item)
        )

    @property
    def approx_fill_ratio(self):
        set_bits = sum(bin(b).count("1") for b in self.bits)
        return set_bits / self.m

    @classmethod
    def optimal_params(cls, n, p):
        m = math.ceil(-n * math.log(p) / (math.log(2) ** 2))
        k = max(1, round((m / n) * math.log(2)))
        return m, k


if __name__ == "__main__":
    bf = BloomFilter(1000, 0.01)
    print("m, k =", bf.m, bf.k)
    for i in range(100):
        bf.add(f"user{i}")
    print("contains user50:", "user50" in bf)
    print("contains nope:", "nope" in bf)
    print("fill ratio:", round(bf.approx_fill_ratio, 3))
