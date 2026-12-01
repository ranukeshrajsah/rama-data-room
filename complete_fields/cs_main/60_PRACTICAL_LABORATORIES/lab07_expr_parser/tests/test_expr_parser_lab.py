import sys
import os
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from expr_parser_lab import parse, evaluate, tokenize, eval_node, ParseError, Node


def test_evaluate_precedence():
    assert evaluate("2 + 3 * 4") == 14.0
    assert evaluate("(2 + 3) * 4") == 20.0
    assert evaluate("10 - 2 - 3") == 5.0
    assert evaluate("2 * 3 / 4") == 1.5


def test_unary_and_parens():
    assert evaluate("-(4)") == -4.0
    assert evaluate("- -3") == 3.0
    assert evaluate("+5") == 5.0
    assert evaluate("2 + 3 * -(4)") == -10.0


def test_numbers():
    assert evaluate("3.14") == 3.14
    assert evaluate("1e3") == 1000.0
    assert evaluate("1.5e-2") == 0.015


def test_ast_shape():
    t = parse("2 + 3")
    assert isinstance(t, Node)
    assert t.kind == "bin"
    assert t.args[0] == "+"
    assert t.args[1].kind == "num"


def test_tokenize():
    assert tokenize("1 + 2") == ["1", "+", "2"]
    assert tokenize("(4)") == ["(", "4", ")"]


def test_division_by_zero():
    with pytest.raises(ParseError):
        evaluate("1 / 0")


def test_parse_errors():
    for bad in ["", "1 +", "* 2", "1 2", "(1 + 2", "1 /", "abc"]:
        with pytest.raises(ParseError):
            evaluate(bad)
