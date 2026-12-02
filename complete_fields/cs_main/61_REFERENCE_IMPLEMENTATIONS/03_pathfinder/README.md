---
id: ref-impl-03-pathfinder
title: "Reference Impl 03 — pathfinder: graph algorithms"
domain: reference_implementations
subdomain: algorithms_and_data_structures
abstract: "Reference implementations of Dijkstra, A*, BFS, and DFS over adjacency-dict graphs, with path reconstruction and unreachable-node handling."
keywords: [dijkstra, astar, bfs, dfs, graph algorithms, shortest path]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["pathfinder.py", "tests/test_pathfinder.py"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/61_REFERENCE_IMPLEMENTATIONS/03_pathfinder/README.md
document_type: index
last_reviewed: 2026-11-24
---

# pathfinder — graph algorithm reference




## What it is
Four canonical graph algorithms in ~100 lines:

- `dijkstra(graph, start)` → distance dict (non-negative weights).
- `shortest_path(graph, start, goal)` → node path or None.
- `astar(graph, start, goal, heuristic)` → path; optimal if heuristic
  admissible (never overestimates).
- `bfs` / `dfs` → traversal orders for unweighted graphs.

Graph representation: `{node: {neighbor: weight}}`.

## Design notes
- Lazy deletion in the priority queue (skip stale entries via dist check).
- Parent-pointer reconstruction for paths; unreachable goal → `None`.
- `shortest_path` breaks early when goal popped (optimal for Dijkstra).

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: **tests pass** on 2026-11-24 (11 tests).

## Limitations
- No negative weights (Dijkstra invalid; use Bellman-Ford).
- No decrease-key (lazy PQ instead — more pushes, same result).
- Recursion in `dfs` → recursion limit on deep graphs.

## Roadmap
- Bellman-Ford (negative weights), Floyd-Warshall (all-pairs).
- Bidirectional Dijkstra; consistent heuristics discussion.
- Iterative DFS; graph loading from edge lists.

## Verification audit (2026-11-24)
10/10 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
