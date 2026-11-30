"""minilang — a tiny compiled language: lexer → parser → stack-VM codegen → VM.

Language:
    program  := stmt*
    stmt     := 'let' NAME '=' expr ';'
              | NAME '=' expr ';'
              | 'print' expr ';'
              | 'if' expr '{' stmt* '}' ('else' '{' stmt* '}')?
              | 'while' expr '{' stmt* '}'
              | expr ';'
    expr     := cmp
    cmp      := add (('=='|'!='|'<'|'<='|'>'|'>=') add)*
    add      := mul (('+'|'-') mul)*
    mul      := unary (('*'|'/'|'%') unary)*
    unary    := '-' unary | primary
    primary  := NUMBER | NAME | '(' expr ')'

Integers only; division truncates toward zero (Python // would floor —
VM uses int(a/b) semantics via trunc division helper).
"""

import re

# ---------------- Lexer ----------------
TOKEN_RE = re.compile(r"""
    \s*(?:(?P<num>\d+)
    |(?P<name>[A-Za-z_]\w*)
    |(?P<op><=|>=|==|!=|[-+*/%(){}=;<>]))
""", re.VERBOSE)
KEYWORDS = {"let", "print", "if", "else", "while"}


def lex(src):
    toks, i = [], 0
    while i < len(src):
        if not src[i:].strip():
            break
        m = TOKEN_RE.match(src, i)
        if not m:
            raise SyntaxError(f"lex error at {i}: {src[i:i+20]!r}")
        i = m.end()
        if m.lastgroup == "num":
            toks.append(("num", int(m.group("num"))))
        elif m.lastgroup == "name":
            w = m.group("name")
            toks.append(("kw" if w in KEYWORDS else "name", w))
        else:
            toks.append(("op", m.group("op")))
    toks.append(("eof", None))
    return toks


# ---------------- Parser (AST as tuples) ----------------
class Parser:
    def __init__(self, toks):
        self.toks, self.i = toks, 0

    def peek(self):
        return self.toks[self.i]

    def next(self):
        t = self.toks[self.i]
        self.i += 1
        return t

    def expect(self, kind, val=None):
        t = self.next()
        if t[0] != kind or (val is not None and t[1] != val):
            raise SyntaxError(f"expected {kind} {val}, got {t}")
        return t

    def parse_program(self):
        stmts = []
        while self.peek()[0] != "eof":
            stmts.append(self.stmt())
        return ("program", stmts)

    def stmt(self):
        k, v = self.peek()
        if k == "kw" and v == "let":
            self.next(); name = self.expect("name")[1]
            self.expect("op", "="); e = self.expr()
            self.expect("op", ";")
            return ("let", name, e)
        if k == "kw" and v == "print":
            self.next(); e = self.expr(); self.expect("op", ";")
            return ("print", e)
        if k == "kw" and v == "if":
            self.next(); c = self.expr(); self.expect("op", "{")
            body = self.block()
            els = None
            if self.peek() == ("kw", "else"):
                self.next(); self.expect("op", "{"); els = self.block()
            return ("if", c, body, els)
        if k == "kw" and v == "while":
            self.next(); c = self.expr(); self.expect("op", "{")
            return ("while", c, self.block())
        # assignment or expr statement
        if k == "name":
            name = v; self.next()
            if self.peek() == ("op", "="):
                self.next(); e = self.expr(); self.expect("op", ";")
                return ("assign", name, e)
            # expression statement starting with name: rebuild as ('expr',('name',n))
            self.i -= 1
            e = self.expr(); self.expect("op", ";")
            return ("expr", e)
        e = self.expr(); self.expect("op", ";")
        return ("expr", e)

    def block(self):
        stmts = []
        while self.peek() != ("op", "}"):
            stmts.append(self.stmt())
        self.expect("op", "}")
        return stmts

    # expression levels
    def expr(self): return self.cmp()

    def cmp(self):
        n = self.add()
        while self.peek() in [("op", o) for o in ("==", "!=", "<", "<=", ">", ">=")]:
            op = self.next()[1]; n = ("cmp", op, n, self.add())
        return n

    def add(self):
        n = self.mul()
        while self.peek()[1] in ("+", "-"):
            op = self.next()[1]; n = ("bin", op, n, self.mul())
        return n

    def mul(self):
        n = self.unary()
        while self.peek()[1] in ("*", "/", "%"):
            op = self.next()[1]; n = ("bin", op, n, self.unary())
        return n

    def unary(self):
        if self.peek() == ("op", "-"):
            self.next(); return ("neg", self.unary())
        return self.primary()

    def primary(self):
        k, v = self.peek()
        if k == "num":
            self.next(); return ("num", v)
        if k == "name":
            self.next(); return ("var", v)
        if self.peek() == ("op", "("):
            self.next(); n = self.expr(); self.expect("op", ")"); return n
        raise SyntaxError(f"unexpected {self.peek()}")


# ---------------- Compiler → stack VM ----------------
def compile(ast):
    code = []

    def emit(op, arg=None):
        code.append((op, arg))

    def gen(node):
        tag = node[0]
        if tag == "num":
            emit("PUSH", node[1])
        elif tag == "var":
            emit("LOAD", node[1])
        elif tag == "neg":
            gen(node[1]); emit("NEG")
        elif tag == "bin":
            gen(node[2]); gen(node[3])
            emit({"+": "ADD", "-": "SUB", "*": "MUL",
                  "/": "DIV", "%": "MOD"}[node[1]])
        elif tag == "cmp":
            gen(node[2]); gen(node[3])
            emit("CMP_" + {"==": "EQ", "!=": "NE", "<": "LT",
                           "<=": "LE", ">": "GT", ">=": "GE"}[node[1]])
        elif tag == "program":
            for s in node[1]:
                gen(s)
        elif tag == "let":
            gen(node[2]); emit("STORE", node[1])
        elif tag == "assign":
            gen(node[2]); emit("STORE", node[1])
        elif tag == "print":
            gen(node[1]); emit("PRINT")
        elif tag == "expr":
            gen(node[1]); emit("POP")
        elif tag == "if":
            gen(node[1])
            jf = len(code); emit("JZ", None)
            for s in node[2]:
                gen(s)
            if node[3] is not None:
                je = len(code); emit("JMP", None)
                code[jf] = ("JZ", len(code))
                for s in node[3]:
                    gen(s)
                code[je] = ("JMP", len(code))
            else:
                code[jf] = ("JZ", len(code))
        elif tag == "while":
            start = len(code)
            gen(node[1])
            jf = len(code); emit("JZ", None)
            for s in node[2]:
                gen(s)
            emit("JMP", start)
            code[jf] = ("JZ", len(code))
        else:
            raise ValueError(f"cannot compile {tag}")

    gen(ast)
    emit("HALT")
    return code


# ---------------- VM ----------------
MAX_STEPS = 1_000_000


def run(code):
    stack, env, out = [], {}, []
    pc, steps = 0, 0

    def trunc_div(a, b):
        if b == 0:
            raise ZeroDivisionError("division by zero")
        q = abs(a) // abs(b)
        return q if (a < 0) == (b < 0) else -q

    while pc < len(code):
        steps += 1
        if steps > MAX_STEPS:
            raise RuntimeError("step limit exceeded (infinite loop?)")
        op, arg = code[pc]
        pc += 1
        if op == "PUSH":
            stack.append(arg)
        elif op == "LOAD":
            if arg not in env:
                raise NameError(f"undefined variable {arg!r}")
            stack.append(env[arg])
        elif op == "STORE":
            env[arg] = stack.pop()
        elif op == "POP":
            stack.pop()
        elif op == "PRINT":
            out.append(stack.pop())
        elif op == "NEG":
            stack.append(-stack.pop())
        elif op in ("ADD", "SUB", "MUL", "DIV", "MOD"):
            b, a = stack.pop(), stack.pop()
            if op == "ADD": stack.append(a + b)
            elif op == "SUB": stack.append(a - b)
            elif op == "MUL": stack.append(a * b)
            elif op == "DIV":
                stack.append(trunc_div(a, b))
            else:
                if b == 0:
                    raise ZeroDivisionError("modulo by zero")
                stack.append(a % b)
        elif op.startswith("CMP_"):
            b, a = stack.pop(), stack.pop()
            rel = op[4:]
            stack.append(int({"EQ": a == b, "NE": a != b, "LT": a < b,
                              "LE": a <= b, "GT": a > b, "GE": a >= b}[rel]))
        elif op == "JZ":
            if stack.pop() == 0:
                pc = arg
        elif op == "JMP":
            pc = arg
        elif op == "HALT":
            break
        else:
            raise ValueError(f"bad opcode {op}")
    return out


def run_source(src):
    return run(compile(Parser(lex(src)).parse_program()))


# ---------------- Demo ----------------
if __name__ == "__main__":
    src = """
        let x = 10;
        let y = 3;
        print x / y;
        print x % y;
        let i = 0;
        while i < 5 { i = i + 1; }
        print i;
        if x > y { print 1; } else { print 0; }
        print -x + 2 * (x - y);
    """
    print("output:", run_source(src))
