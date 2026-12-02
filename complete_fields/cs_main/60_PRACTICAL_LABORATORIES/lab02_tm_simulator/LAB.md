---
id: lab02
title: "Lab 02 — Turing Machine Simulator"
domain: practical_laboratories
subdomain: theory_of_computation
abstract: "Build a small-step Turing machine simulator, define machines as transition tables, and verify acceptance/rejection/looping behavior."
keywords: [turing machine, simulator, computability, halting problem, lab]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["tm_simulator.py in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/60_PRACTICAL_LABORATORIES/lab02_tm_simulator/LAB.md
document_type: document
last_reviewed: 2026-11-24
---

# Lab 02 — Turing Machine Simulator




## 1. Title
Turing Machine Simulator.

## 2. Objective
Implement a generic TM interpreter; encode recognizers; observe halting vs
non-halting behavior empirically.

## 3. Theory
- TM = (Q, Γ, Σ, δ, q0, q_accept, q_reject); tape unbounded one-way-infinite
  here (head clamped at 0 on left — a deliberate simplification).
- Halting problem is undecidable in general; simulators need step limits.
- Reference: Turing 1936 (see 57_RESEARCH_LITERATURE).

## 4. Prerequisites
Basic Python dicts; comfort with state machines; read 07_THEORY_OF_COMPUTATION.

## 5. Environment
Python 3.9+ stdlib only. Verified `/opt/anaconda3/bin/python3` (3.14).

## 6. Tools
`tm_simulator.py`; optional `trace=True` flag for step logs.

## 7. Source code
`lab02_tm_simulator/tm_simulator.py` — `simulate()` + two example machines.

## 8. Instructions
1. `cd lab02_tm_simulator`
2. `/opt/anaconda3/bin/python3 tm_simulator.py`
3. Define your own `transitions` dict; call `simulate(TM, input)`.

## 9. Expected behavior
`aa` accepted; `ab`/`a` rejected; increment machine transforms `1110`→`XXX1`.

## 10. Test cases
Built-in asserts for accept/reject/transform; add a looping machine (e.g.,
state that moves right forever) and confirm `result == "loop"` at max_steps.

## 11. Expected output
`TM checks passed: accept reject reject XXX1`

## 12. Performance analysis
O(steps × tape-symbols) — fine for teaching; each step is dict lookup.
Step limit prevents infinite runs; `trace` logging is O(steps) memory.

## 13. Common errors
- Missing transition → treated as reject (design choice; document it).
- Head moving left at position 0 clamps instead of erroring — tape is
  one-way-infinite, not two-way.
- Forgetting blank `_` symbol handling → premature reject.

## 14. Debugging
Use `trace=True` and inspect `(state, head, symbol)` sequence; print tape
after each step for small inputs; reduce `max_steps`.

## 15. Security
None (offline computation). Note step-limit is a safety bound against
accidental infinite loops, analogous to resource limits in sandboxes.

## 16. Extensions
- Two-way infinite tape (offset head index).
- Multi-tape TM; enumerate small TMs (busy beaver) with fuel limits.
- Compile TM transition tables to Python and benchmark vs direct code.

## 17. Exercises
1. Build a TM that accepts strings with even number of `a`s.
2. Build unary addition `1^m 0 1^n` → `1^(m+n)`.
3. Show a machine that never halts but produces output pattern.

## 18. References
- Turing 1936 paper (literature_db.json lit-turing-1936).
- Sipser, Introduction to the Theory of Computation, ch. 3.
- 07_THEORY_OF_COMPUTATION section of this corpus.

## Verification audit (2026-11-24)
6/6 tests pass (tests/test_tm_simulator.py). Verified 2026-11-24.
