---
id: sp-01-exprcalc
title: "Project 01 — exprcalc: recursive-descent arithmetic evaluator"
domain: software_projects
subdomain: programming_languages_and_parsing
abstract: "A dependency-free Python expression parser/evaluator demonstrating tokenization, recursive-descent parsing, operator precedence, and error handling."
keywords: [expression parser, recursive descent, tokenizer, arithmetic, python]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["project source code in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/54_SOFTWARE_PROJECTS/01_exprcalc/README.md
document_type: index
last_reviewed: 2026-11-24
---

# exprcalc


## Requirements
Python 3.9+. No third-party packages.

## Architecture
- `exprcalc.py` — tokenizer (`tokenize`), recursive-descent `_Parser`
  (`expr` → `term` → `factor`), public `evaluate` / `evaluate_safe`.
- Grammar: `+ - * /`, parentheses, unary `+`/`-`, integer & float literals
  including scientific notation.

## Design notes
- Single-pass tokenizer driven by one regex; parse errors raise `ParseError`
  with position context where available.
- Evaluation is direct (no AST) — values are computed during the parse.
- Division by zero is rejected at parse time.

## Limitations
- No variables, functions, exponentiation, or implicit multiplication.
- Returns `float` always; no arbitrary-precision integer mode.
- Not hardened against pathological deep nesting (recursion limit applies).

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: tests pass on 2026-11-24 (anaconda Python 3.14).

## Roadmap
- Build an AST so expressions can be inspected/optimized/compiled.
- Add `**`, `%`, comparisons, and a REPL.
- Add fuzz/property tests against Python's own `eval` on sanitized input.

## Verification audit (2026-11-24)
9/9 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
