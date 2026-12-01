import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bloomfilter import BloomFilter


class TestBasics(unittest.TestCase):
    def test_no_false_negatives(self):
        bf = BloomFilter(100, 0.01)
        items = [f"item{i}" for i in range(50)]
        for it in items:
            bf.add(it)
        for it in items:
            self.assertIn(it, bf)

    def test_probable_member(self):
        bf = BloomFilter(1000, 0.01)
        bf.add("hello")
        self.assertIn("hello", bf)
        self.assertNotIn("definitely-not-added-xyz", bf)

    def test_optimal_params(self):
        m, k = BloomFilter.optimal_params(1000, 0.01)
        # m ≈ 9585 bits, k ≈ 7
        self.assertGreater(m, 9000)
        self.assertEqual(k, 7)

    def test_empty_filter(self):
        bf = BloomFilter(10, 0.05)
        self.assertNotIn("anything", bf)

    def test_multiple_filters_independent(self):
        bf1 = BloomFilter(100, 0.01)
        bf2 = BloomFilter(100, 0.01)
        bf1.add("shared")
        self.assertIn("shared", bf1)
        self.assertNotIn("shared", bf2)

    def test_int_items(self):
        bf = BloomFilter(50, 0.01)
        bf.add(42)
        self.assertIn(42, bf)


if __name__ == "__main__":
    unittest.main()
