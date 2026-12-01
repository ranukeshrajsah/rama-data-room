"""Lab 7: expression parser lab — recursive descent evaluator with AST.

Extends the project-01 evaluator by building an AST you can inspect,
transform, and compile. Grammar:
    expr   := term (('+'|'-') term)*
    term   := factor (('*'|'/') factor)*
    factor := ('-'|'+') factor | '(' expr ')' | NUMBER
"""

import re

TOKEN_RE = re.compile(r"\s*(\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|[+\-*/()])")


class ParseError(Exception):
    pass


def tokenize(s):
    toks, i = [], 0
    while i < len(s):
        m = TOKEN_RE.match(s, i)
        if not m:
            raise ParseError(f"bad char at {i}: {s[i]!r}")
        toks.append(m.group(1))
        i = m.end()
    return toks


class Node:
    def __init__(self, kind, *args):
        self.kind, self.args = kind, args

    def __repr__(self):
        return f"{self.kind}{self.args}"


def parse(s):
    toks = tokenize(s)
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else None

    def eat(t=None):
        tok = peek()
        if tok is None or (t and tok != t):
            raise ParseError(f"expected {t}, got {tok}")
        pos[0] += 1
        return tok

    def expr():
        node = term()
        while peek() in ("+", "-"):
            op = eat()
            node = Node("bin", op, node, term())
        return node

    def term():
        node = factor()
        while peek() in ("*", "/"):
            op = eat()
            node = Node("bin", op, node, factor())
        return node

    def factor():
        tok = peek()
        if tok == "-":
            eat(); return Node("neg", factor())
        if tok == "+":
            eat(); return factor()
        if tok == "(":
            eat("("); n = expr(); eat(")"); return n
        if tok and re.fullmatch(r"\d+(\.\d+)?([eE][+-]?\d+)?", tok):
            eat(); return Node("num", float(tok))
        raise ParseError(f"unexpected {tok!r}")

    if not toks:
        raise ParseError("empty")
    tree = expr()
    if peek() is not None:
        raise ParseError(f"trailing {peek()!r}")
    return tree


def eval_node(node):
    k = node.kind
    if k == "num":
        return node.args[0]
    if k == "neg":
        return -eval_node(node.args[0])
    if k == "bin":
        op, l, r = node.args
        lv, rv = eval_node(l), eval_node(r)
        if op == "+": return lv + rv
        if op == "-": return lv - rv
        if op == "*": return lv * rv
        if rv == 0: raise ParseError("division by zero")
        return lv / rv
    raise ParseError(f"bad node {k}")


def evaluate(s):
    return eval_node(parse(s))


if __name__ == "__main__":
    t = parse("2 + 3 * -(4)")
    print("AST:", t)
    assert evaluate("2 + 3 * -(4)") == -10.0
    assert evaluate("(1 + 2) * 3") == 9.0
    try:
        evaluate("1 / 0")
    except ParseError as e:
        print("caught:", e)
    print("expression parser lab checks passed.")
