import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from search import SearchEngine, tokenize


class TestTokenizer(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(tokenize("Hello, WORLD! 123"), ["hello", "world", "123"])


class TestIndexing(unittest.TestCase):
    def test_add_and_vocab(self):
        se = SearchEngine()
        se.add("d1", "the quick brown fox")
        se.add("d2", "the lazy dog")
        self.assertEqual(len(se), 2)
        self.assertIn("fox", se.index)
        self.assertEqual(se.index["the"]["d1"], 1)

    def test_term_frequency(self):
        se = SearchEngine()
        se.add("d1", "cat cat cat dog")
        self.assertEqual(se.index["cat"]["d1"], 3)

    def test_remove(self):
        se = SearchEngine()
        se.add("d1", "alpha beta")
        self.assertTrue(se.remove("d1"))
        self.assertFalse(se.remove("d1"))
        self.assertEqual(se.search("alpha"), [])


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.se = SearchEngine()
        self.se.add_many({
            "d1": "python is a popular programming language",
            "d2": "java is another programming language",
            "d3": "cats and dogs are pets",
            "d4": "programming in python and java",
        })

    def test_and(self):
        self.assertEqual(self.se.search("python programming"), ["d1", "d4"])
        # d1: python1+prog1=2 ; d4: prog1+python1=2 -> tie broken by id

    def test_or(self):
        res = self.se.search("cats java", op="OR")
        self.assertEqual(set(res), {"d2", "d3", "d4"})

    def test_ranking(self):
        self.se.add("d5", "python python python")
        self.assertEqual(self.se.search("python")[0], "d5")

    def test_empty_query(self):
        self.assertEqual(self.se.search("   "), [])

    def test_bad_op(self):
        with self.assertRaises(ValueError):
            self.se.search("x", op="XOR")

    def test_no_match(self):
        self.assertEqual(self.se.search("nonexistent"), [])


if __name__ == "__main__":
    unittest.main()
