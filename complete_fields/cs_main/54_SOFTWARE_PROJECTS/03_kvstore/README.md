---
id: sp-03-kvstore
title: "Project 03 — kvstore: persistent key-value store"
domain: software_projects
subdomain: data_and_storage
abstract: "A minimal dict-backed KV store with atomic JSON snapshot persistence; demonstrates API design, serialization, and durability trade-offs."
keywords: [key-value store, persistence, json, atomic-rename, python]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["project source code in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/54_SOFTWARE_PROJECTS/03_kvstore/README.md
document_type: index
last_reviewed: 2026-11-24
---

# kvstore




## Requirements
Python 3.9+ stdlib only.

## Architecture
- Single `KVStore` class over a Python dict.
- Optional `path`: after every mutation the whole store is serialized to
  JSON and atomically renamed into place (`tmp` + `os.replace`).

## Design notes
- `get` supports a default; `delete` returns whether the key existed.
- Keys are sorted for deterministic dumps.
- Values must be JSON-serializable when persistence is enabled.

## Limitations
- O(n) write amplification per mutation; no WAL, compaction, indexes,
  transactions, TTL, or concurrency control.
- Whole-file rewrite is unsuitable beyond toy scale (contrast with LSM
  trees in real KV stores like RocksDB/LevelDB).

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: tests pass on 2026-11-24.

## Roadmap
- Append-only log + periodic compaction; batch flushes.
- Optional sqlite3 backend for a real on-disk engine.
- Thread lock or async API.

## Verification audit (2026-11-24)
4/4 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
