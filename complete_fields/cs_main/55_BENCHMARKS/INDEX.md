---
id: bm-index
title: "55_BENCHMARKS — Index"
domain: benchmarks
subdomain: reference_databases
abstract: "Index of the benchmarks database: methodology-only entries for industry and academic benchmarks; no measured results are claimed."
keywords: [benchmarks, methodology, spec-cpu, linpack, mlperf, ycsb]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["benchmarks_db.json"]
evidence_class: officially_specified
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/55_BENCHMARKS/INDEX.md
document_type: index
last_reviewed: 2026-11-24
---

# Benchmarks Database

`benchmarks_db.json` contains **15 entries**. Per corpus policy, entries
describe *what* is measured and *how* to reproduce it — **no performance
numbers are stored or implied**. Any result cited elsewhere in the corpus
must carry hardware, software, and measurement provenance.





## Entries by category

| Category | IDs |
|---|---|
| CPU compute | bm-spec-cpu, bm-linpack, bm-coremark, bm-stream |
| Databases / storage | bm-tpc-c, bm-ycsb |
| Graph / analytics | bm-graph500, bm-web-search |
| ML / AI | bm-mlperf, bm-deepbench |
| Sorting / kernels | bm-sorts, bm-sort-benchmark-suite |
| Parallel / GPU | bm-nas-parallel, bm-rodinia |
| Graphics | bm-heaven |

## Evidence classes used
- `officially_specified` — governed spec or public harness exists.
- `widely_accepted_practice` — common community benchmark, no audit.
- `preliminary` — academic microbenchmark, limited adoption.

## Verification
All entries verified for existence and methodology description on
2026-11-24 against public benchmark documentation. No entry contains
measured results.
