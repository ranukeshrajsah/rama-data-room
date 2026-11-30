import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from kvstore import KVStore


class TestKVStore(unittest.TestCase):
    def test_basic_ops(self):
        kv = KVStore()
        kv.set("a", 1)
        kv.set("b", {"x": [1, 2]})
        self.assertEqual(kv.get("a"), 1)
        self.assertEqual(kv.get("missing", "d"), "d")
        self.assertIn("b", kv)
        self.assertEqual(kv.keys(), ["a", "b"])
        self.assertEqual(len(kv), 2)

    def test_delete(self):
        kv = KVStore()
        kv.set("a", 1)
        self.assertTrue(kv.delete("a"))
        self.assertFalse(kv.delete("a"))
        self.assertNotIn("a", kv)

    def test_persistence(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "kv.json")
            kv = KVStore(path)
            kv.set("name", "rama")
            kv.set("n", 7)
            self.assertTrue(os.path.exists(path))

            kv2 = KVStore(path)
            self.assertEqual(kv2.get("name"), "rama")
            self.assertEqual(kv2.get("n"), 7)

            kv2.delete("n")
            kv3 = KVStore(path)
            self.assertNotIn("n", kv3)
            self.assertFalse(os.path.exists(path + ".tmp"))

    def test_memory_only(self):
        kv = KVStore()
        kv.set("x", 1)
        kv2 = KVStore()
        self.assertIsNone(kv2.get("x"))


if __name__ == "__main__":
    unittest.main()
