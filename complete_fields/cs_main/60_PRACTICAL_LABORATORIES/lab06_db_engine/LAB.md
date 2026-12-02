---
id: lab06
title: "Lab 06 — Database Engine Construction"
domain: practical_laboratories
subdomain: databases
abstract: "Build a minimal in-memory relational engine: schema'd tables, validated inserts, WHERE filtering with six comparison ops, and column projection."
keywords: [database, relational, sql, query engine, lab]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["db_engine_lab.py in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/60_PRACTICAL_LABORATORIES/lab06_db_engine/LAB.md
document_type: document
last_reviewed: 2026-11-24
---

# Lab 06 — Database Engine Construction



## 1. Title
DB Engine Lab.

## 2. Objective
Implement table/row storage, insert validation, predicate evaluation, and
projection — the kernel of a relational engine before SQL parsing.

## 3. Theory
- Relational model: tables = sets of tuples (Codd 1970).
- Selection σ and projection π are the two core relational operators.
- Full scans here; real engines add indexes (B-tree), cost-based planning.

## 4. Prerequisites
Python dicts/lists; basic SQL SELECT syntax knowledge.

## 5. Environment
Python 3.9+ stdlib. Verified `/opt/anaconda3/bin/python3`.

## 6. Tools
`db_engine_lab.py`; optional sqlite3 for comparison queries.

## 7. Source code
`lab06_db_engine/db_engine_lab.py` — `Database`/`Table`/`_match`.

## 8. Instructions
1. `cd lab06_db_engine`
2. `/opt/anaconda3/bin/python3 db_engine_lab.py`
3. Extend: add ORDER BY, aggregates (COUNT/AVG), or a second table + join.

## 9. Expected behavior
WHERE `gpa >= 3.5` returns ada & cid; assertion passes.

## 10. Test cases
- Column mismatch on insert → DBError.
- Unknown column in WHERE/projection → DBError.
- Type-incomparable comparison returns no rows (toy semantics).

## 11. Expected output
`[{'name': 'ada', 'gpa': 3.9}, {'name': 'cid', 'gpa': 3.5}]` + pass message.

## 12. Performance analysis
Selection is O(rows × conditions); projection copies dicts. For teaching
scale (<10⁴ rows) fine. Real engines: B-tree index O(log n) lookup,
vectorized/columnar storage, query optimizer cost model.

## 13. Common errors
- `set(row) != set(columns)` rejects missing AND extra correctly, but
  silently allows duplicate-free order differences — intended.
- TypeError caught → returns False; hides bugs vs strict typing (NULL
  semantics differ in SQL: `NULL >= 3.5` is UNKNOWN, not false-match).
- Mutation of stored rows possible since dicts are shared — defensive copy.

## 14. Debugging
Print `Table.rows` after inserts; unit-test `_match` directly; compare
against `sqlite3` in-memory DB running equivalent SQL.

## 15. Security
- No injection surface (no SQL string parsing) — but if you add a parser,
  parameterized queries are mandatory.
- Untrusted row data could exhaust memory (no limits) — note for hardening.

## 16. Extensions
- Persist to JSON/SQLite; add B-tree index on one column.
- Simple SQL lexer/parser for `SELECT cols FROM t WHERE c op v`.
- Hash join between two tables; GROUP BY with aggregates.

## 17. Exercises
1. Implement `ORDER BY` (multi-key) and `LIMIT`.
2. Add `COUNT(*)`/`AVG(col)` aggregates.
3. Time full scan vs a dict index you build on `id`.

## 18. References
- Codd 1970 relational model paper (lit-codd-1970).
- 21_DATABASES corpus section; toydb project (54_SOFTWARE_PROJECTS/07).
- Garcia-Molina, Ullman, Widom, Database Systems: The Complete Book.

## Verification audit (2026-11-24)
5/5 tests pass (tests/test_db_engine_lab.py). Verified 2026-11-24.
