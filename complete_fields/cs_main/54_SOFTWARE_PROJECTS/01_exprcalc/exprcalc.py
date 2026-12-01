"""exprcalc — a tiny recursive-descent arithmetic expression evaluator.

Grammar:
    expr    := term (('+' | '-') term)*
    term    := factor (('*' | '/') factor)*
    factor  := ('-' | '+') factor | '(' expr ')' | NUMBER

Supports + - * / parentheses, unary +/-, floats. No variables, no functions.
Pure Python 3.9+, no dependencies.
"""

import re

TOKEN_RE = re.compile(r"\s*(\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|[+\-*/()])")
NUM_RE = re.compile(r"\d+(\.\d+)?([eE][+-]?\d+)?")


class ParseError(Exception):
    """Raised for malformed input, bad characters, or division by zero."""


def tokenize(source):
    """Split *source* into a list of token strings."""
    tokens = []
    i = 0
    while i < len(source):
        m = TOKEN_RE.match(source, i)
        if not m:
            raise ParseError(f"unexpected character at position {i}: {source[i]!r}")
        tokens.append(m.group(1))
        i = m.end()
    return tokens


class _Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def eat(self, expected=None):
        tok = self.peek()
        if tok is None:
            raise ParseError(f"unexpected end of input, expected {expected!r}")
        if expected is not None and tok != expected:
            raise ParseError(f"expected {expected!r}, got {tok!r}")
        self.pos += 1
        return tok

    def expr(self):
        value = self.term()
        while self.peek() in ("+", "-"):
            op = self.eat()
            rhs = self.term()
            value = value + rhs if op == "+" else value - rhs
        return value

    def term(self):
        value = self.factor()
        while self.peek() in ("*", "/"):
            op = self.eat()
            rhs = self.factor()
            if op == "/":
                if rhs == 0:
                    raise ParseError("division by zero")
                value = value / rhs
            else:
                value = value * rhs
        return value

    def factor(self):
        tok = self.peek()
        if tok == "-":
            self.eat()
            return -self.factor()
        if tok == "+":
            self.eat()
            return self.factor()
        if tok == "(":
            self.eat("(")
            value = self.expr()
            self.eat(")")
            return value
        if tok is not None and NUM_RE.fullmatch(tok):
            self.eat()
            return float(tok)
        raise ParseError(f"unexpected token {tok!r}")


def evaluate(source):
    """Evaluate an arithmetic expression string and return a float."""
    if not isinstance(source, str):
        raise ParseError("expression must be a string")
    tokens = tokenize(source)
    if not tokens:
        raise ParseError("empty expression")
    parser = _Parser(tokens)
    value = parser.expr()
    leftover = parser.peek()
    if leftover is not None:
        raise ParseError(f"unexpected trailing token {leftover!r}")
    return value


def evaluate_safe(source, default=float("nan")):
    """Like evaluate() but returns *default* on ParseError instead of raising."""
    try:
        return evaluate(source)
    except ParseError:
        return default
