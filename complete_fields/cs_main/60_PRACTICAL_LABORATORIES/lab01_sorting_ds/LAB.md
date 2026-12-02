---
id: lab01
title: "Lab 01 — Sorting & Data Structures"
domain: practical_laboratories
subdomain: algorithms_and_data_structures
abstract: "Hands-on lab implementing quicksort, mergesort, binary search, and heap-based top-k selection, with complexity analysis and empirical checks."
keywords: [sorting, quicksort, mergesort, binary search, heap, lab]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["sorting_ds_lab.py in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/60_PRACTICAL_LABORATORIES/lab01_sorting_ds/LAB.md
document_type: document
last_reviewed: 2026-11-24
---

# Lab 01 — Sorting & Data Structures






## 1. Title
Sorting & Data Structures Lab.

## 2. Objective
Implement and compare comparison sorts; practice binary search and
priority-queue (heap) selection; connect code to Big-O analysis.

## 3. Theory
- Quicksort: partition around pivot; average O(n log n), worst O(n²).
- Mergesort: stable divide-and-conquer, guaranteed O(n log n), O(n) space.
- Binary search: O(log n) on sorted data.
- Top-k via bounded min-heap: O(n log k).

## 4. Prerequisites
Python basics; recursion; lists; Big-O notation.

## 5. Environment
Any machine with Python 3.9+. Verified on anaconda Python 3.14
(`/opt/anaconda3/bin/python3`).

## 6. Tools
`sorting_ds_lab.py` (this directory); `time`/`random` stdlib; optional
`pytest`.

## 7. Source code
`lab01_sorting_ds/sorting_ds_lab.py` — implementations + `__main__` checks.

## 8. Instructions
1. `cd lab01_sorting_ds`
2. `/opt/anaconda3/bin/python3 sorting_ds_lab.py`
3. Modify pivot strategy (first/middle/random) and re-run.

## 9. Expected behavior
Script prints sorted sample and "All checks passed".

## 10. Test cases
Built-in asserts: quicksort==sorted, mergesort==sorted, binary_search hit/miss,
top_k correctness on 50 random ints.

## 11. Expected output
`All checks passed. Sample: [38, 47, ...]` (seeded random → deterministic).

## 12. Performance analysis
- Quicksort O(n log n) avg / O(n²) worst (sorted input with middle pivot is
  fine; first-element pivot on sorted input degrades).
- Mergesort always O(n log n) but allocates.
- Heap top-k O(n log k) beats full sort for small k.
Empirical: time 10⁵–10⁶ random ints and observe scaling.

## 13. Common errors
- Binary search on unsorted input → wrong index.
- Forgetting stability requirement → mergesort needed over quicksort.
- Heap sign mistakes (max-heap via negation) → top_k returns wrong end.

## 14. Debugging
Print intermediate partitions; verify invariant `left ≤ pivot ≤ right`;
test on edge cases: [], [1], duplicates, already-sorted, reverse-sorted.

## 15. Security
No security surface (pure computation). Note: quicksort worst case can be
induced by adversarial input — relevant to DoS in sorting untrusted data.

## 16. Extensions
- Iterative quicksort with explicit stack; introsort (quicksort→heapsort fallback).
- TimSort (Python's actual sort) study; external merge sort for big data.
- Benchmark vs `sorted()`; profile with `cProfile`/`timeit`.

## 17. Exercises
1. Add median-of-three pivot and measure worst-case resistance.
2. Implement `k_largest` returning unsorted set; compare heap vs sort.
3. Prove/experimentally verify mergesort stability.

## 18. References
- Knuth, TAOCP Vol. 3 (Sorting and Searching).
- Cormen et al., Introduction to Algorithms, ch. 2/6/7.
- Hoare 1961 (quicksort), Dijkstra 1959 (in literature_db.json).

## Verification audit (2026-11-24)
4/4 tests pass (tests/test_sorting_ds_lab.py). BUG FIXED during audit: top_k(a, k=0) raised IndexError on empty heap; guarded with `heap and`. Verified 2026-11-24.
