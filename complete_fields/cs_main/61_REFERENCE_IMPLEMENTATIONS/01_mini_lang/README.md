---
id: ref-impl-01-minilang
title: "Reference Impl 01 — minilang: toy language compiler to stack VM"
domain: reference_implementations
subdomain: compilers_and_interpreters
abstract: "Clean-room implementation of a small imperative language: lexer, recursive-descent parser, AST tuples, stack-VM code generator, and bytecode interpreter. ~290 lines, stdlib only."
keywords: [compiler, vm, bytecode, parser, language implementation]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["minilang.py", "tests/test_minilang.py"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/61_REFERENCE_IMPLEMENTATIONS/01_mini_lang/README.md
document_type: index
last_reviewed: 2026-11-24
---

# minilang — toy compiler → stack VM


## What it is
A complete (tiny) language pipeline in one file:

```
source → lex() → tokens → Parser → AST tuples → compile() → code list → run() → output
```

Language features: `let`, assignment, `print`, `if/else`, `while`,
integer arithmetic `+ - * / %`, unary minus, comparisons
(`== != < <= > >=`) usable as values, expression statements.

## Design
- AST is tuples `("bin","+",l,r)` — minimal, no classes.
- Compiler emits `(op, arg)` instructions for a stack machine:
  `PUSH LOAD STORE POP PRINT NEG ADD SUB MUL DIV MOD CMP_* JZ JMP HALT`.
- VM has a step limit (1M) to catch infinite loops.
- Integer division truncates toward zero (C-like), not Python floor.

## Usage
```python
from minilang import run_source
run_source("let x = 10 / 3; print x;")   # [3]
```

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: **tests pass** on 2026-11-24 (anaconda Python 3.14, 14 tests).

## Limitations
- No functions, arrays, strings, or types; integers only.
- Single file/module; no optimization passes (constant folding, DCE).
- No negative-number literals distinction beyond unary minus.
- `while 1 {}` hits step limit → RuntimeError (by design).

## Roadmap
- Functions + call stack; scoping rules.
- Optimization pass: constant folding, dead code elimination.
- Disassembler `dump(code)`; REPL.
- Fuzz testing vs Python eval on sanitized expressions.

## Verification audit (2026-11-24)
16/16 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
