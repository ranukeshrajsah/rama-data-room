---
id: sp-04-scheduler
title: "Project 04 — scheduler: discrete-event CPU scheduling simulator"
domain: software_projects
subdomain: operating_systems_and_concurrency
abstract: "Simulates FCFS, non-preemptive SJF, and round-robin scheduling on one CPU, reporting per-job and average wait/turnaround times."
keywords: [cpu scheduling, round robin, sjf, fcfs, simulation, os]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["project source code in this directory"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/54_SOFTWARE_PROJECTS/04_scheduler/README.md
document_type: index
last_reviewed: 2026-11-24
---

# scheduler

## Requirements
Python 3.9+ stdlib only.

## Architecture
- `scheduler.py` — `simulate(jobs, policy, quantum)` implements a
  single-CPU event loop: admit arrivals, pick next job per policy, advance
  to min(next arrival, job end / quantum expiry).
- Policies: `fcfs`, `sjf` (non-preemptive), `rr` (preemptive, quantum arg).

## Design notes
- Jobs carry `id, arrival, service`; results add `start, finish, wait,
  turnaround`.
- Floating-point times compared with epsilon `1e-9`.
- Ties in arrival order are broken deterministically by job id.
- Round-robin requeues expired jobs at the back of the ready list.

## Limitations
- Single CPU only; no I/O bursts, multi-level queues, priorities,
  preemptive SJF, or aging.
- RR quantum-expiry vs arrival tie-breaking is a simplification.
- No random workload generator (left for labs).

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: tests pass on 2026-11-24.

## Roadmap
- Add preemptive SJF/priority/MLFQ, multi-core model, and a trace-driven
  mode (e.g., reading real scheduler logs).

## Verification audit (2026-11-24)
10/10 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
