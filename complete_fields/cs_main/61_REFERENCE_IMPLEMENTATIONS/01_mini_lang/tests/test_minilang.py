import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from minilang import lex, compile, run, run_source, Parser


class TestLexer(unittest.TestCase):
    def test_tokens(self):
        toks = lex("let x = 1 + 2;")
        kinds = [t[0] for t in toks]
        self.assertEqual(kinds[:5], ["kw", "name", "op", "num", "op"])

    def test_bad_char(self):
        with self.assertRaises(SyntaxError):
            lex("let @ = 1;")


class TestRunSource(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(run_source("print 2 + 3 * 4;"), [14])

    def test_precedence_and_parens(self):
        self.assertEqual(run_source("print (2 + 3) * 4;"), [20])

    def test_variables(self):
        out = run_source("let x = 5; let y = x * 2; print y;")
        self.assertEqual(out, [10])

    def test_assignment(self):
        out = run_source("let x = 1; x = x + 41; print x;")
        self.assertEqual(out, [42])

    def test_division_truncates(self):
        self.assertEqual(run_source("print -7 / 2;"), [-3])  # trunc toward 0, not floor
        self.assertEqual(run_source("print 7 % 3;"), [1])

    def test_comparisons(self):
        self.assertEqual(run_source("print 1 < 2; print 2 <= 2; print 3 == 3; print 4 != 4;"),
                         [1, 1, 1, 0])

    def test_if_else(self):
        out = run_source("if 1 < 2 { print 10; } else { print 20; } if 5 < 1 { print 30; }")
        self.assertEqual(out, [10])

    def test_while_loop(self):
        out = run_source("let i = 0; while i < 5 { i = i + 1; } print i;")
        self.assertEqual(out, [5])

    def test_nested_loops(self):
        src = "let s = 0; let i = 0; while i < 3 { let j = 0; while j < 3 { s = s + 1; j = j + 1; } i = i + 1; } print s;"
        self.assertEqual(run_source(src), [9])

    def test_expr_statement(self):
        self.assertEqual(run_source("let x = 3; x + 4; print x;"), [3])

    def test_errors(self):
        with self.assertRaises(NameError):
            run_source("print y;")
        with self.assertRaises(ZeroDivisionError):
            run_source("print 1 / 0;")
        with self.assertRaises(RuntimeError):
            run_source("while 1 { }", )
        with self.assertRaises(SyntaxError):
            run_source("let = ;")

    def test_undefined_var(self):
        with self.assertRaises(NameError):
            run_source("let x = y;")


class TestCompiler(unittest.TestCase):
    def test_emits_halt(self):
        code = compile(Parser(lex("print 1;")).parse_program())
        self.assertEqual(code[-1][0], "HALT")

    def test_jump_patch(self):
        code = compile(Parser(lex("if 1 { print 2; }")).parse_program())
        ops = [c[0] for c in code]
        self.assertIn("JZ", ops)
        self.assertIn("PRINT", ops)


if __name__ == "__main__":
    unittest.main()
