---
id: sp-07-toydb
title: "Project 07 — toydb: minimal in-memory relational engine"
domain: software_projects
subdomain: databases
abstract: "Table/row model with typed-column validation, WHERE filtering across six comparison operators, and column projection — a teaching DB engine without SQL parsing."
keywords: [database, relational, sql, query engine, python]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["project source code in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/54_SOFTWARE_PROJECTS/07_toydb/README.md
document_type: index
last_reviewed: 2026-11-24
---

# toydb


## Requirements
Python 3.9+ stdlib only.

## Architecture
- `toydb.py` — `Database` owns named `Table`s; a table stores rows as
  dicts constrained to its declared columns.
- `select(name, where, columns)` filters via `(col, op, value)` triples
  with ops `= != < <= > >=`; incomparable types yield no match.

## Design notes
- Insert validates exact column-set match (missing/extra rejected).
- Projection copies only requested columns.
- Type mismatches in comparisons return False rather than raising —
  deliberate toy semantics.

## Limitations
- No SQL parser, joins, aggregation, indexes, transactions, NULL semantics,
  persistence, or query planner.
- Full table scans only; rows stored as dicts (high memory overhead).

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: tests pass on 2026-11-24.

## Roadmap
- Minimal SQL lexer/parser front-end over this engine.
- B-tree index on a column; GROUP BY / ORDER BY.
- Optional sqlite3-backed persistence adapter.

## Verification audit (2026-11-24)
9/9 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
