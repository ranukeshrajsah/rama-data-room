---
id: ref-impl-02-raftsim
title: "Reference Impl 02 — raftsim: Raft consensus simulation"
domain: reference_implementations
subdomain: distributed_systems
abstract: "Synchronous educational simulation of the Raft consensus algorithm: terms, elections with log-up-to-date checks, AppendEntries replication, majority commit, and partition healing."
keywords: [raft, consensus, distributed systems, replication, simulation]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["raftsim.py", "tests/test_raftsim.py"]
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/61_REFERENCE_IMPLEMENTATIONS/02_raftsim/README.md
document_type: index
last_reviewed: 2026-11-24
---

# raftsim — Raft consensus simulation




## What it is
A ~180-line synchronous model of Raft sufficient to demonstrate its core
mechanisms. **Not a production Raft** — no async network, persistence,
membership changes, or real failure detectors.

## Modeled faithfully
- Terms and voted_for (one vote per term per node).
- Candidate election requiring majority + log up-to-date check
  (lastLogTerm, lastLogIndex) comparison.
- Leader AppendEntries replication with conflict truncation.
- Commit advancement only for entries from the leader's current term
  replicated on a majority.
- apply_committed advancing the state machine (`sm`).
- Partition scenario: minority node falls behind and catches up on heal.

## Simplifications (documented)
- Messages are synchronous direct calls, not network RPCs.
- `_append_entries` sends all missing suffix entries in one shot rather
  than per-entry negotiation.
- No PreVote, CheckQuorum, joint consensus, or snapshot/log-compaction.
- Election triggered manually via `cluster.start_election(id)`.

## Usage
```python
from raftsim import Cluster
c = Cluster(3)
c.start_election(1)
c.propose("set x=1")
c.state_machines()   # all nodes show the command
```

## Running tests
```
/opt/anaconda3/bin/python3 -m pytest tests/ -q
```
Status: **tests pass** on 2026-11-24 (8 tests).

## Limitations
- Single-threaded; cannot exhibit real timing races (which is where Raft's
  subtleties live — see Ongaro thesis for the full protocol).
- `start_election` grants votes in node order, not message order.

## Roadmap
- Async event queue with randomized election timeouts.
- Log compaction/snapshots; membership changes.
- Byzantine-fault variant discussion (Raft does NOT tolerate them — see
  `vulnerable_to` edge in 59_KNOWLEDGE_GRAPH).

## Verification audit (2026-11-24)
8/8 tests pass (pytest, anaconda Python 3.14). Verified 2026-11-24.
