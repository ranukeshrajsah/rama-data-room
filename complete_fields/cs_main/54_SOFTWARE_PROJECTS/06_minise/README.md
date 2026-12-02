---
id: sp-06-minise
title: "Project 06 — minise: toy full-text search engine"
domain: software_projects
subdomain: information_retrieval
abstract: "In-memory inverted-index search engine with AND/OR queries and term-frequency ranking; demonstrates core IR concepts in ~100 lines."
keywords: [search engine, inverted index, information retrieval, tf, python]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["project source code in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/54_SOFTWARE_PROJECTS/06_minise/README.md
document_type: index
last_reviewed: 2026-11-24
---

# minise



## Requirements
Python 3.9+ stdlib only.

## Architecture
- `search.py` — `SearchEngine` keeps `docs` (id→text) and an inverted
  index `term -> {doc_id: tf}`. `add`/`remove`/`add_many` maintain the
  index; `search(query, op)` supports AND/OR and ranks by summed TF.

## Design notes
- Tokenizer is lowercase alphanumeric runs — deliberately naive (no
  stemming/stopwords).
- Deletion removes postings only for terms present in the doc.
- Ranking is raw term frequency, ties broken by doc id for determinism.

## Limitations
- In-memory only; no persistence, ranking beyond TF (no IDF/BM25), phrase
  or fuzzy queries, or incremental updates at scale.
- `remove` iterates `set(tokenize(text))` — correct but O(doc length).

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: tests pass on 2026-11-24.

## Roadmap
- Add IDF/BM25 scoring, phrase positions, serialization (pickle/JSON),
  and a simple CLI.

## Verification audit (2026-11-24)
10/10 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
