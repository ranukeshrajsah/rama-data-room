---
id: eq-cap-flp-theorems
agent: agent_foundations_math
created: 2026-11-24
updated: 2026-11-24
version: "0.1"
title: "CAP Theorem and FLP Impossibility"
domain: equations_and_theorems
subdomain: distributed-systems
evidence_class: mathematical_result
verification_status: textbook_standard
status: DRAFT COMPLETE
keywords: [CAP theorem, FLP, distributed systems, consistency, availability]
sources: [Brewer 2000, Gilbert-Lynch 2002, Fischer-Lynch-Paterson 1985]
related: [eq-hierarchy-theorems, cs-foundations-definition-scope, eq-pigeonhole-principle]
corpus_id: computer_science
corpus_path: complete_fields/cs_main/49_EQUATIONS_AND_THEOREMS/cs_cap_flp_theorems.md
document_type: document
last_reviewed: 2026-11-24
---

# CAP Theorem and FLP Impossibility

- **Name**: CAP Theorem (Brewer's conjecture, Gilbert–Lynch proof); FLP Impossibility (Fischer–Lynch–Paterson)
- **Formal statement**: **CAP**: In a distributed system subject to network partitions, you can have at most two of: **C**onsistency (all nodes see the same data), **A**vailability (every request gets a response), **P**artition tolerance (system continues despite network splits). Equivalently: under partition, choose C or A. **FLP**: No deterministic consensus protocol can guarantee termination in an asynchronous system with even one crash failure.
- **Expression**: CAP: $C \wedge A \wedge P$ impossible under partition; choose two. FLP: $\forall$ deterministic protocol $\Pi$, $\exists$ execution with crash failure where $\Pi$ never decides.
- **Symbol definitions**: Consistency = linearizability/serializability; Availability = every non-failing node responds; Partition tolerance = system operates despite message delays/loss; Asynchronous system = no bound on message delay; Crash failure = node stops responding.
- **Preconditions**: CAP assumes network partitions occur; FLP assumes asynchrony (unbounded message delay) and at least one crash failure.
- **Assumptions**: CAP: shared-data distributed system. FLP: deterministic protocol, asynchronous message passing, crash faults only.
- **Proof/derivation**: **CAP** (Gilbert–Lynch): during a partition, nodes can't distinguish "partition" from "slow network." To remain available, each side must answer independently → risk of inconsistency (both accept conflicting writes). To remain consistent, a side must refuse → sacrifice availability. Formalized via indistinguishability of executions. **FLP**: construct an infinite non-deciding execution via bivalent configurations — every deterministic protocol has a bivalent initial configuration (commutativity argument), and from any bivalent config there's always a reachable bivalent config (indistinguishability), so the protocol never decides.
- **Interpretation**: Fundamental impossibility results for distributed systems — they explain why distributed databases must choose trade-offs (CP vs. AP systems) and why consensus is hard (need randomization, partial synchrony, or failure detectors to escape FLP).
- **Example**: **CAP**: MongoDB defaults to AP (availability during partitions, eventual consistency); HBase/Bigtable choose CP (consistency, refuse writes during partitions). **FLP**: explains why Paxos/Raft need partial synchrony assumptions or timeouts; why real consensus protocols use randomization or failure detectors.
- **Applications**: Distributed database design (choosing consistency vs. availability); consensus protocol design (Paxos, Raft, PBFT); system architecture (microservices, eventual consistency models); blockchain design (Byzantine fault tolerance variants).
- **Limitations**: CAP is often oversimplified — real systems offer tunable consistency (e.g., Dynamo-style sloppy quorums); FLP applies only to deterministic async crash-fault models — randomized protocols, partial synchrony, and Byzantine models have different results (e.g., PBFT tolerates Byzantine faults under partial synchrony).
- **Related**: eq-hierarchy-theorems, cs-foundations-definition-scope, eq-pigeonhole.
- **References**: Brewer (2000); Gilbert & Lynch (2002) "Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services"; Fischer–Lynch–Paterson (1985) "Impossibility of distributed consensus with one faulty process".
