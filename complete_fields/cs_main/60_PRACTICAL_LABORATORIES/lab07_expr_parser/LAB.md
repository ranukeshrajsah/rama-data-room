---
id: lab07
title: "Lab 07 — Expression Parser & AST Construction"
domain: practical_laboratories
subdomain: programming_languages_and_compilers
abstract: "Build a recursive-descent parser producing an AST for arithmetic expressions, then evaluate, print, and transform the tree."
keywords: [parser, ast, recursive descent, expression, compiler, lab]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["expr_parser_lab.py in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/60_PRACTICAL_LABORATORIES/lab07_expr_parser/LAB.md
document_type: document
last_reviewed: 2026-11-24
---

# Lab 07 — Expression Parser & AST Construction






## 1. Title
Expression Parser Lab.

## 2. Objective
Parse arithmetic expressions into an explicit AST (vs project-01's
evaluate-during-parse), then write tree-walking evaluators/transformers —
the core pattern of interpreters and compilers.

## 3. Theory
- Recursive descent mirrors grammar: expr → term → factor.
- AST separates parsing (syntax) from evaluation (semantics).
- Precedence: `*`/`/` bind tighter than `+`/`-`; unary minus highest;
  parentheses override.

## 4. Prerequisites
Grammar notation (BNF); recursion; Python classes.

## 5. Environment
Python 3.9+ stdlib. Verified `/opt/anaconda3/bin/python3`.

## 6. Tools
`expr_parser_lab.py`; optional `ast` module (Python's own) for comparison.

## 7. Source code
`lab07_expr_parser/expr_parser_lab.py` — tokenizer, `Node`, `parse`,
`eval_node`, `evaluate`.

## 8. Instructions
1. `cd lab07_expr_parser`
2. `/opt/anaconda3/bin/python3 expr_parser_lab.py`
3. Add operators (`^`, `%`, comparisons) or variables with an env dict.

## 9. Expected behavior
AST printed for `2 + 3 * -(4)`; evaluations and div-by-zero check pass.

## 10. Test cases
- `2+3*4=14`, `(2+3)*4=20`, `-(2+3)=-5`, `1/0` → ParseError.
- Trailing tokens, empty input, bad chars → ParseError.

## 11. Expected output
`AST: bin('+', num(2.0,), bin('*', num(3.0,), neg(num(4.0,),)))`
`caught: division by zero` + pass message.

## 12. Performance analysis
Parse O(tokens); eval O(nodes). AST enables reuse: parse once, evaluate
many times, optimize (constant folding), or compile to bytecode/postfix.

## 13. Common errors
- Left vs right associativity bugs (`10-3-2` must be `(10-3)-2`).
- Unary minus precedence: `-2^2` ambiguity (here: `(-2)^2`-style since no `^`).
- Forgetting to check trailing tokens → silent partial parse.
- Recursion depth on `((((...))))` — iterative shunting-yard alternative.

## 14. Debugging
- Print tokens then AST; write `Node.__repr__` (done).
- Unit-test `eval_node` on hand-built trees.
- Compare `ast.parse` of same expression via Python's `ast` module.

## 15. Security
- This parser evaluates arithmetic only — safe. If extended to `eval()`
  user input or added function calls, it becomes an injection vector;
  never `eval()` untrusted strings.

## 16. Extensions
- Shunting-yard algorithm (iterative, no recursion).
- Constant folding pass; variable bindings via env dict.
- Compile AST to Python bytecode or postfix/RPN evaluator.
- Add `%`, `**`, comparison ops returning booleans.

## 17. Exercises
1. Prove your grammar is unambiguous (each string one parse).
2. Implement constant folding: `2+3*4` → `Node("num",14)`.
3. Add variables: `x + 2*y` with env `{"x":1,"y":3}` → 7.

## 18. References
- Aho/Ullman dragon book ch. on syntax-directed translation.
- exprcalc project (54_SOFTWARE_PROJECTS/01) for the no-AST variant.
- 10_COMPILERS_AND_INTERPRETERS corpus section.

## Verification audit (2026-11-24)
7/7 tests pass (tests/test_expr_parser_lab.py). Verified 2026-11-24.
