---
id: ref-impl-04-bloomfilter
title: "Reference Impl 04 — bloomfilter: probabilistic membership"
domain: reference_implementations
subdomain: data_structures
abstract: "Classic Bloom filter: space-efficient approximate set membership with tunable false-positive rate, using double hashing over SHA-256."
keywords: [bloom filter, probabilistic, hashing, data structures]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["bloomfilter.py", "tests/test_bloomfilter.py"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/61_REFERENCE_IMPLEMENTATIONS/04_bloomfilter/README.md
document_type: index
last_reviewed: 2026-11-24
---

# bloomfilter — reference implementation


## What it is
Textbook Bloom filter (Bloom 1970): bit array + k hash functions.
Membership queries may return false positives but never false negatives
for inserted items.

## Design
- `m = -n·ln(p)/(ln2)²` bits, `k = (m/n)·ln2` hashes — standard optimal
  sizing formulas.
- Positions computed via double hashing over SHA-256 (`h_i = h1 + i·h2
  mod m`) — avoids k independent hash functions; `m` threaded per-filter.
- Bit array stored as `bytearray` for compactness.

## Usage
```python
bf = BloomFilter(expected_items=1000, false_positive_rate=0.01)
bf.add("url")
"url" in bf        # True (definitely added)
"other" in bf      # maybe — check before expensive lookup
```

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: **tests pass** on 2026-11-24 (6 tests).

## Limitations
- No deletion (would need counting Bloom filter).
- False positive rate degrades as items exceed `expected_items`.

## Roadmap
- Counting filter variant; blocked Bloom filter; Cuckoo filter.
- Remove global by threading `m` through hashing.
- Empirical FPR measurement vs theoretical bound.

## Verification audit (2026-11-24)
6/6 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
