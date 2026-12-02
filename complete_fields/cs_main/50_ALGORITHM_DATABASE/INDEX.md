---
id: db.algorithm_database_index
title: Algorithm Database Index
domain: computer_science
subdomain: algorithms
abstract: Index and schema documentation for the algorithm database — entry structure, field definitions, categories covered, and usage guidance for algorithms.json.
keywords: [algorithm-database, index, schema, algorithms.json, reference]
agent: agent_algorithms_ds
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: [internal corpus]
evidence_class: widely_accepted_practice
related: [alg.* treatises in 05_ALGORITHMS, ds.* treatises in 06_DATA_STRUCTURES]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/50_ALGORITHM_DATABASE/INDEX.md
document_type: index
last_reviewed: 2026-11-24
---

# Algorithm Database Index











## Contents

- `algorithms.json` — JSON array of 41 algorithm entries.
- `implementations/` — executable Python reference implementations with tests.
- This file — schema and usage documentation.

## Schema (24 fields per entry)

Each entry in `algorithms.json` is an object with these fields:

| Field | Type | Description |
|---|---|---|
| name | string | Algorithm name |
| category | string | sorting, searching, graph, string, geometric, numerical, number-theory, combinatorial, compression, data-structure |
| problem | string | Problem statement |
| input_spec | string | Input format/assumptions |
| output_spec | string | Output format |
| preconditions | string | Required conditions |
| core_idea | string | Key insight |
| formal_description | string | Mathematical formulation/recurrence |
| pseudocode | string | Pseudocode as text |
| correctness_proof_sketch | string | Proof outline (not full proof) |
| time_best_case | string | Best-case time complexity |
| time_average_case | string | Average-case time complexity |
| time_worst_case | string | Worst-case time complexity |
| space_complexity | string | Space complexity |
| practical_implementation_notes | string | Engineering guidance |
| edge_cases | string | Boundary conditions |
| limitations | string | Known weaknesses |
| variants | array | Related variants |
| related_algorithms | array | Cross-references |
| applications | array | Use cases |
| references | array | Citations |
| deterministic | boolean | Whether algorithm is deterministic |
| stability | string | Stable/unstable/not_applicable/other |
| auxiliary_space | string | Extra space beyond input |

![Degree distribution P(k)∝k^−γ (γ≈2.2, scale-free)](assets/powerlaw.png) <!-- asset:cs_main-powerlaw.png -->

![Richardson convergence — trapezoid error vs h](assets/convergence.png) <!-- asset:cs_main-convergence.png -->

## Categories and Counts

| Category | Entries |
|---|---|
| sorting | 3 (merge, quick, heap) |
| searching | 2 (binary, quickselect) |
| graph | 14 (dijkstra, bellman-ford, floyd-warshall, kruskal, prim, boruvka, max-flow, dfs, bfs, topo-sort, min-cut, karger, hopcroft-karp, 0-1 bfs) |
| string | 6 (kmp, boyer-moore, rabin-karp, aho-corasick, suffix-array, edit-distance) |
| geometric | 2 (convex hull, closest pair) |
| numerical | 5 (bisection, newton, fft, gaussian elim, strassen) |
| number-theory | 3 (miller-rabin, pollard-rho, ntt) |
| combinatorial | 1 (gale-shapley) |
| compression | 1 (huffman) |
| data-structure | 4 (union-find, bst, heap, hash table) |

## Usage

```python
import json
algorithms = json.load(open('algorithms.json'))
# filter by category
sorting = [a for a in algorithms if a['category'] == 'sorting']
# lookup by name
by_name = {a['name']: a for a in algorithms}
```

## Implementations

`implementations/` contains runnable Python implementations of core algorithms (sorting, searching, graph traversal, MST, shortest paths, string matching, heaps, union-find) with a pytest test suite. Run with:

```
/opt/anaconda3/bin/python3 -m pytest implementations/ -v
```
