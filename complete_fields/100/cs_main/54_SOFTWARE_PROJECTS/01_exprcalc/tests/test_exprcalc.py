import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from exprcalc import evaluate, evaluate_safe, ParseError, tokenize


class TestTokenize(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(tokenize("1 + 2*3"), ["1", "+", "2", "*", "3"])

    def test_bad_char(self):
        with self.assertRaises(ParseError):
            tokenize("1 & 2")


class TestEvaluate(unittest.TestCase):
    def test_precedence(self):
        self.assertAlmostEqual(evaluate("2 + 3 * 4"), 14.0)
        self.assertAlmostEqual(evaluate("(2 + 3) * 4"), 20.0)

    def test_division(self):
        self.assertAlmostEqual(evaluate("10 / 4"), 2.5)

    def test_division_by_zero(self):
        with self.assertRaises(ParseError):
            evaluate("1 / 0")

    def test_unary(self):
        self.assertAlmostEqual(evaluate("-3 + 5"), 2.0)
        self.assertAlmostEqual(evaluate("-(2 + 3)"), -5.0)

    def test_floats(self):
        self.assertAlmostEqual(evaluate("1.5e2 + .5" if False else "1.5e2 + 0.5"), 150.5)

    def test_errors(self):
        for bad in ["", "1 +", "(1", "1 2", "a+b", "1/0"]:
            with self.assertRaises(ParseError, msg=bad):
                evaluate(bad)

    def test_safe(self):
        self.assertTrue(math.isnan(evaluate_safe("oops")))
        self.assertEqual(evaluate_safe("2+2"), 4.0)


if __name__ == "__main__":
    unittest.main()
