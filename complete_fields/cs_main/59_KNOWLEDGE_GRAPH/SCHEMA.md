---
id: kg-schema
title: "59_KNOWLEDGE_GRAPH — Schema"
domain: knowledge_graph
subdomain: reference_data
abstract: "Schema documentation for the corpus knowledge graph: entity types, relationship types, field definitions, provenance and confidence conventions."
keywords: [knowledge graph, entities, relationships, provenance, confidence, jsonl]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["entities.jsonl", "relationships.jsonl", "gen_kg.py"]
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/59_KNOWLEDGE_GRAPH/SCHEMA.md
document_type: document
last_reviewed: 2026-11-24
---

# Knowledge Graph Schema





## Files
- `entities.jsonl` — one JSON object per entity (639 entities).
- `relationships.jsonl` — one JSON object per directed edge (863 edges).
- `gen_kg.py` — deterministic generator; **edit this, not the .jsonl files**,
  then re-run `/opt/anaconda3/bin/python3 gen_kg.py`.

## Entity record
```json
{
  "id": "ent-<slug>",
  "type": "<entity class>",
  "name": "display name",
  "description": "one-sentence summary",
  "domain": "corpus domain tag",
  "provenance": "how this entity was created",
  "confidence": "high|medium|low",
  "created": "2026-11-24"
}
```

### Entity types (15 classes + extension)
| type | count | examples |
|---|---|---|
| paper | 87 | Turing 1936, Vaswani 2017, Brown 2020, DeepSeek 2025 |
| researcher | 134 | Alan Turing, Leslie Lamport, Yann LeCun, Sophie Wilson |
| concept | 76 | halting problem, entropy, cache, REST, ACID |
| theorem | 14 | Cook-Levin, FLP, Shannon-Hartley, Savitch |
| algorithm | 60 | quicksort, Paxos, Raft, SHA-256, LoRA, FlashAttention |
| language | 27 | C, Python, Haskell, SQL, Rust, Smalltalk |
| hardware | 22 | x86-64, GPU, TPU, FPGA, RISC-V, HBM |
| protocol | 24 | TCP, UDP, HTTP, TLS, QUIC, MQTT, gRPC |
| standard | 30 | IEEE 754, POSIX, Unicode, UTF-8, X.509 |
| model | 31 | Transformer, BERT, ResNet, GPT-4, Mamba |
| dataset | 18 | ImageNet, MNIST, GLUE, COCO, LAION-5B |
| problem | 17 | SAT, consensus, sorting, knapsack, max-flow |
| tool | 35 | Git, GCC, LLVM, Docker, Kubernetes, PyTorch |
| institution | 53 | Bell Labs, MIT, Stanford, DeepMind, OpenAI |
| datastructure | 11 | B-tree, LSM tree, trie, skip list, segment tree |

`institution` and `datastructure` are extensions beyond the minimal class
list — needed to model research-affiliation edges and classic data
structures; flagged here for the spec owner.

## Relationship record
```json
{
  "id": "rel-NNNN",
  "source": "ent-...",
  "target": "ent-...",
  "type": "<relation class>",
  "confidence": "high|medium|low",
  "provenance": "...",
  "created": "2026-11-24",
  "note": "optional human-readable qualifier (e.g., 'authorship: ...')"
}
```

### Relationship types — all 25 spec classes instantiated
`is_a, implements, extends, depends_on, compiles_to, executes_on,
communicates_with, stores, transforms, encodes*, decodes, verifies, proves,
optimizes, replaces, supersedes, compatible_with, vulnerable_to, mitigates,
derived_from, evaluated_by, based_on, specialization_of, related_to,
contradicted_by`

`encodes` is instantiated once (UTF-8 → Unicode, noting it encodes code
points as byte sequences). `related_to`
carries an optional `note` for semantics like authorship/affiliation where
the spec relation set has no dedicated verb.

## Semantics notes
- Edges are **directed**; `related_to` is symmetric in intent but stored once.
- `confidence` reflects curation certainty, not truth of the underlying
  science; `low` marks illustrative/debated links (e.g., Hypercomputation
  vs Church-Turing thesis).
- Provenance is uniform for now (`agent_references manual curation +
  derived from 55/56/57/58 databases`); per-source provenance can be added
  by extending the generator.

## Validation performed (2026-11-24, coverage pass 2)
- All relationship endpoints resolve to existing entity ids (0 dangling).
- JSON parses cleanly per line; no duplicate entity ids or edges.
- Coverage pass 2 expanded the graph from 218/285 to 639 entities / 863
  edges, adding landmark papers (crypto, distributed systems, LLM-era),
  researchers, algorithms, data structures, languages, protocols,
  standards, model families, datasets, problems, tools and institutions.
