---
id: ds-05-consensus
title: "Consensus Protocols: Paxos, Raft, and Beyond"
domain: distributed-systems
subdomain: theory
description: "Distributed consensus algorithms that enable nodes to agree on a value despite failures: Paxos (the original, complex protocol), Raft (the understandable alternative), and their variants (Multi-Paxos, Raft groups). Covers the consensus problem, safety and liveness properties, leader election, log replication, and practical implementations."
abstract: "This treatise develops the theory and practice of distributed consensus. It defines the consensus problem precisely (agreement, validity, termination), presents Paxos—the seminal protocol by Lamport with its proposer/acceptor/learner roles, phases, and the infamous difficulty of understanding it—then develops Raft as the more understandable alternative: leader election, log replication, safety guarantees, and membership changes. It covers variants (Multi-Paxos, Raft groups, flexible Paxos), Byzantine fault tolerance (PBFT), and practical systems built on consensus (etcd, Consul, TiKV, CockroachDB). It discusses the FLP impossibility result and how partial synchrony assumptions make consensus possible in practice."
keywords: [consensus, Paxos, Raft, leader election, log replication, Byzantine, FLP, distributed agreement]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Lamport — 'The Part-Time Parliament', ACM TOCS 1998"
  - "Ongaro & Ousterhout — 'In Search of an Understandable Consensus Algorithm', USENIX ATC 2014"
  - "Ongaro — 'Consensus: Bridging Theory and Practice', PhD dissertation 2014"
  - "Castro & Liskov — 'Practical Byzantine Fault Tolerance', OSDI 1999"
evidence_class: mathematically_proven
related: [ds-01-foundations, ds-04-coordination, ds-07-distributed-transactions]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/05_consensus.md
document_type: document
last_reviewed: 2026-11-25
---

# Consensus Protocols: Paxos, Raft, and Beyond






## 1. The Consensus Problem

Consensus is the problem of getting a group of nodes to agree on a single value, despite failures and asynchrony. Formally, a consensus protocol must satisfy:

- **Agreement**: all correct nodes decide the same value.
- **Validity**: the decided value was proposed by some node.
- **Termination**: all correct nodes eventually decide.

In asynchronous systems, the **FLP impossibility result** (Fischer, Lynch, Paterson 1985) proves that no deterministic consensus protocol can guarantee termination with even one crash failure—if messages can be delayed arbitrarily, a node can't distinguish a slow peer from a failed one.

Practical systems assume **partial synchrony**: there exists a bound $GST$ after which message delays are bounded. This makes consensus possible (with probabilistic or timeout-based termination).

## 2. Paxos

Paxos, introduced by Leslie Lamport (1998), is the seminal consensus protocol. It's notoriously difficult to understand, but its ideas underpin many systems.

### 2.1 Roles

- **Proposer**: initiates proposals with a unique proposal number.
- **Acceptor**: votes on proposals; majority must accept.
- **Learner**: learns the chosen value.

### 2.2 Phases

**Phase 1a — Prepare:**
Proposer sends `prepare(n)` to acceptors, where $n$ is a proposal number higher than any seen.

**Phase 1b — Promise:**
Acceptor promises not to accept proposals numbered less than $n$. If it has already accepted a proposal, it returns the highest-numbered accepted proposal's value and number.

**Phase 2a — Accept:**
Proposer sends `accept(n, v)` where $v$ is the value from phase 1b (if any) or its own value.

**Phase 2b — Accepted:**
Acceptor accepts if it hasn't promised a higher number. If majority accepts, value is chosen.

### 2.3 Safety Argument

The protocol ensures that if a value is chosen, all future chosen values are the same. Key invariant: if a proposal with value $v$ is chosen, then every higher-numbered proposal that gets majority acceptance must also have value $v$ (or a value that leads to $v$).

### 2.4 Variants

- **Multi-Paxos**: optimize for repeated consensus (log replication) by electing a stable leader; skip phase 1 for subsequent proposals.
- **Flexible Paxos**: allow different quorum sizes for phase 1 and 2 (e.g., 3 of 5 for prepare, 2 of 5 for accept)—improves availability.
- **Fast Paxos**: allow learners to propose directly; conflicts resolved by classic Paxos.

## 3. Raft

Raft (Ongaro & Ousterhout, 2014) was designed for understandability. It decomposes consensus into three subproblems: leader election, log replication, safety.

### 3.1 Server States

- **Follower**: passive; responds to RPCs; starts elections on timeout.
- **Candidate**: starts election; requests votes.
- **Leader**: handles all client requests; replicates log entries.

### 3.2 Leader Election

- **Terms**: monotonically increasing integers; each term has at most one leader.
- **Election timeout**: randomized (150–300ms typical); if no heartbeat, follower becomes candidate.
- **RequestVote RPC**: candidate requests votes; voters grant if candidate's log is at least as up-to-date (higher term, or same term and longer log).
- **Majority vote**: candidate needs majority to become leader.

### 3.3 Log Replication

- **Log entries**: each entry has term, index, command.
- **AppendEntries RPC**: leader sends entries to followers; followers append if consistent.
- **Commit**: leader commits entry when replicated on majority; notifies followers.
- **Apply**: state machine applies committed entries in order.

### 3.4 Safety

Raft guarantees:
- **Leader completeness**: if entry committed in term $T$, it appears in logs of leaders for terms $> T$.
- **State machine safety**: if server applies entry at index $i$, no other server applies different entry at index $i$.
- **Election restriction**: voters only vote for candidates with up-to-date logs.

### 3.5 Membership Changes

Raft supports joint consensus for membership changes: add/remove servers safely without downtime. New configuration takes effect only after both old and new majorities agree.

## 4. Comparison: Paxos vs Raft

| Aspect | Paxos | Raft |
|---|---|---|
| Understandability | Low (infamous) | High (designed for clarity) |
| Leader | Proposer (any node) | Stable leader per term |
| Terms | Proposal numbers | Terms with election timeout |
| Log | Implicit | Explicit log entries |
| Membership | Fixed | Joint consensus |
| Performance | Similar | Similar |
| Adoption | Google Chubby, Megiddo | etcd, Consul, TiKV, CockroachDB |

Raft has largely won mindshare due to understandability; Paxos remains in legacy systems and research.

## 5. Byzantine Fault Tolerance

Crash fault tolerance (Paxos, Raft) assumes nodes fail by stopping. **Byzantine fault tolerance (BFT)** handles nodes that behave arbitrarily (malicious, buggy).

### 5.1 PBFT (Practical Byzantine Fault Tolerance)

Castro & Liskov (1999): tolerate $f$ Byzantine faults with $3f+1$ replicas. Three phases: pre-prepare, prepare, commit. Uses cryptographic signatures and view changes for leader failure.

- **Performance**: ~1K–10K tx/sec; higher latency than crash fault tolerance.
- **Use cases**: blockchains (Hyperledger Fabric, Tendermint), multi-party computation, aerospace.

### 5.2 Other BFT

- **Tendermint**: BFT for blockchains; simple, fast.
- **HotStuff**: linear communication complexity; used in Diem/Libra.
- **HoneyBadger**: asynchronous BFT; no timing assumptions.

## 6. Consensus in Practice

### 6.1 etcd

- **Raft**: 3 or 5 members; linearizable reads/writes.
- **MVCC**: versioned key-value store.
- **Watch**: long-polling for changes.
- **Use**: Kubernetes state storage.

### 6.2 TiKV / CockroachDB

- **Raft groups**: each range (data partition) has its own Raft group.
- **Multi-raft**: thousands of Raft groups for scalability.
- **Use**: distributed SQL databases.

### 6.3 Consul

- **Raft**: server agents form Raft cluster for KV store.
- **Gossip**: SWIM protocol for membership/health dissemination.

### 6.4 Spanner

- **Paxos groups**: each span (data partition) has Paxos replicas.
- **TrueTime**: atomic clocks + GPS for external consistency.
- **Use**: Google Cloud Spanner.

## 7. Performance and Trade-offs

- **Latency**: consensus requires majority round-trip; ~1–5ms in datacenter.
- **Throughput**: ~10K–100K ops/sec for single Raft group; scales with partitioning (multi-raft).
- **Availability**: tolerate minority failures; majority must be reachable.
- **Consistency**: linearizable (strong) vs sequential (weaker, faster).

## 8. Failure Modes

- **Split-brain**: two leaders in same term—prevented by majority vote and term checks.
- **Log divergence**: followers have different logs—resolved by leader overwriting follower logs.
- **Membership changes**: must use joint consensus to avoid split-brain during reconfiguration.
- **Clock skew**: Raft uses terms, not wall-clock time; robust to skew.

## 9. Summary

Consensus is the foundation of reliable distributed systems: it enables agreement on values, leader election, and log replication despite failures. Paxos is the theoretical foundation; Raft is the practical implementation that prioritized understandability. Byzantine fault tolerance extends to untrusted environments. Modern systems (etcd, TiKV, CockroachDB, Consul) use consensus for their core guarantees. Understanding consensus is understanding how distributed systems achieve correctness in the face of failure.

## 10. Consensus Properties and Proofs

### 10.1 Formal Specification

A consensus protocol solves the **consensus problem**: a set of processes, each with an input value, must agree on a single output value. The three properties:

- **Agreement**: no two correct processes decide different values.
- **Validity**: the decided value was proposed by some process (non-triviality: not a hardcoded constant).
- **Termination**: every correct process eventually decides.

In asynchronous systems with even one crash failure, FLP proved termination cannot be guaranteed deterministically. Practical protocols sacrifice *deterministic* termination for *probabilistic* termination: timeouts introduce randomness (randomized election timeouts), so termination is guaranteed with probability 1 rather than certainty.

### 10.2 Raft Safety Proof Sketch

Raft's correctness rests on the **Leader Completeness Property**: if a log entry is committed in a given term, that entry will be present in the logs of leaders for all higher-numbered terms. Proof by induction on term number:

- **Base case**: trivially true for the first term.
- **Inductive step**: assume leader completeness holds for terms $\leq T$. Consider leader $L$ elected in term $T+1$. For $L$ to win election, its log must be at least as up-to-date as a majority of voters. Since committed entries from term $T$ are on a majority of servers, at least one voter in $L$'s majority has the committed entry. The voting restriction (voters reject candidates with less up-to-date logs) ensures $L$'s log contains all committed entries from earlier terms. $L$ then replicates its log to followers, preserving the property.

This proof is why Raft's election restriction is critical: without it, a server with a stale log could win election and overwrite committed entries, violating safety.

### 10.3 Paxos Safety Argument

Paxos safety follows from quorum intersection: any two majorities share at least one acceptor. The key invariant: **if a proposal with value $v$ is chosen, then every higher-numbered proposal that is accepted must have value $v$**. Proof sketch: when a proposer in phase 2 learns the highest-numbered accepted proposal from phase 1b, it must adopt that value. Since phase 1b responses come from a majority, and any chosen value came from a majority, the intersection guarantees the proposer learns about the chosen value (or a later one). By induction on proposal numbers, all chosen values are equal.

## 11. Raft Mechanics: A Detailed Walkthrough

### 11.1 Terms and Elections

Raft divides time into **terms**, each beginning with an election. Terms are integers, persisted on stable storage, monotonically increasing. Each term has at most one leader; if no leader emerges, a new election starts in the next term.

**Election timeout**: randomized between $[T_{min}, T_{max}]$ (typical 150–300ms). If a follower receives no AppendEntries heartbeat within the timeout, it becomes a candidate: increments term, votes for itself, sends RequestVote RPCs.

**RequestVote**: candidate requests votes with `(term, candidateId, lastLogIndex, lastLogTerm)`. Voter grants if:
- Voter's term < candidate's term, OR
- Voter already voted in this term for this candidate, OR
- Candidate's log is at least as up-to-date (higher lastLogTerm, or same term and $\geq$ lastLogIndex).

Candidate needs majority votes to win. If split vote, timeout and retry in new term.

### 11.2 Log Replication

Each log entry: `(term, index, command)`. Leader sends AppendEntries RPCs:

```
AppendEntries(term, leaderId, prevLogIndex, prevLogTerm, entries[], leaderCommit)
```

Follower checks: is `prevLogIndex`/`prevLogTerm` in its log? If yes, append entries; if no, reject (leader decrements `prevLogIndex` and retries). This is the **consistency check** that ensures followers' logs match the leader's prefix.

**Commit rule**: leader commits an entry when it's replicated on a majority *and* the entry is from the leader's current term (Raft's optimization to avoid committing old-term entries that might be overwritten). Once committed, leader applies to state machine and notifies followers via subsequent AppendEntries (`leaderCommit` field).

### 11.3 Safety Mechanisms

- **Election restriction**: voters only vote for candidates with up-to-date logs (prevents stale leader).
- **Leader completeness**: committed entries appear in all future leaders' logs (proof above).
- **State machine safety**: if server applies entry at index $i$, no other server applies a different entry at index $i$.
- **Log matching**: if two logs contain an entry with same index and term, they're identical in all preceding entries (follows from AppendEntries consistency check).

### 11.4 Membership Changes

Raft uses **joint consensus** for membership changes: old and new configurations must both agree. This prevents split-brain during reconfiguration:

1. Leader appends `C_{old,new}` entry (joint config: old + new members).
2. Once committed, append `C_{new}` entry (new config only).
3. Now operate under new config.

Single-server changes (add/remove one node) can use a simpler protocol, but joint consensus is the general safe approach.

## 12. Paxos: Understanding the Infamous Protocol

### 12.1 The Roles

- **Proposer**: initiates consensus by sending proposals with unique numbers.
- **Acceptor**: votes on proposals; majority must accept for value to be chosen.
- **Learner**: learns chosen value (often same as acceptors or separate for read scaling).

### 12.2 The Two Phases

**Phase 1 (Prepare/Promise)**:
- Proposer picks proposal number $n$ (unique, higher than any seen).
- Sends `prepare(n)` to all acceptors.
- Acceptor promises not to accept proposals numbered $< n$. If it has already accepted a proposal, it returns `(acceptedN, acceptedV)` of the highest-numbered accepted proposal.

**Phase 2 (Accept/Accepted)**:
- Proposer sends `accept(n, v)` where $v$ is:
  - The value from phase 1b if any acceptor returned an accepted proposal, OR
  - The proposer's own value if no acceptor had accepted anything.
- Acceptor accepts if it hasn't promised a higher number.
- If majority accepts, value is **chosen**.

### 12.3 Why It's Hard

Paxos is hard because:
- **Multiple proposers** can race; the protocol must handle conflicts.
- **Acceptor promises** create subtle dependencies on proposal numbers.
- **Learner notification** is often glossed over.
- **Liveness** requires a distinguished proposer or randomized backoff.

Multi-Paxos optimizes by electing a stable leader who skips phase 1 for subsequent proposals, making it resemble Raft—but the underlying safety argument is the same.

### 12.4 Flexible Paxos

Howard et al. (2016) showed phase 1 and phase 2 quorums need not be the same size, as long as they intersect. This allows tuning: larger phase 1 quorum (more promises, harder to get) + smaller phase 2 quorum (easier to commit) improves availability during partial failures.

## 13. Consensus Variants and Extensions

### 13.1 Multi-Paxos

Optimizes Paxos for repeated consensus (log replication): elect a stable leader; leader skips phase 1 for subsequent proposals (acceptors already promised for that leader's proposal number). Effectively turns Paxos into leader-based replication like Raft, but with Paxos' safety guarantees.

### 13.2 Raft Groups / Multi-Raft

For scalability, partition data into ranges; each range has its own Raft group. TiKV and CockroachDB use this: thousands of Raft groups, each handling a small key range. Consensus load distributes across groups; no single leader bottleneck.

### 13.3 Byzantine Consensus

PBFT (see treatise 06) extends consensus to Byzantine faults with $3f+1$ replicas and cryptographic signatures. Tendermint and HotStuff improve scalability for blockchains.

### 13.4 Consensus for External Consistency

Spanner uses Paxos groups for replication but adds **TrueTime** (GPS + atomic clocks) for external consistency: commit-wait ensures transactions appear to happen at a timestamp after commit, giving linearizable semantics across datacenters without sacrificing availability.

## 14. Practical Consensus: etcd Deep Dive

### 14.1 etcd Architecture

- **Raft cluster**: 3 or 5 members; leader handles writes; followers serve reads (with `--linearizable` for strong reads).
- **MVCC storage**: every key has `mod_revision`; old versions retained for watches and point-in-time reads.
- **Watch**: long-polling for key changes; efficient for Kubernetes controllers.
- **Lease**: time-bound keys; auto-expire; used for leader election and service registration.

### 14.2 etcd Performance

- **Writes**: ~10K–50K ops/sec (Raft replication bottleneck).
- **Reads**: ~100K+ ops/sec (followers can serve serializable reads).
- **Latency**: ~1–5ms within datacenter.

etcd is not for high-throughput data; it's for coordination metadata (Kubernetes state, service discovery, config).

### 14.3 etcd Failure Modes

- **Disk fsync latency**: slow disk → slow Raft commits → cluster instability. Use SSDs, monitor `etcd_disk_wal_fsync_duration_seconds`.
- **MVCC history growth**: without compaction, memory/disk grows unboundedly. Schedule periodic `compact`.
- **Split-brain**: prevented by Raft's majority vote and term checks; can't have two leaders in same term.
- **Network partition**: minority side can't commit writes (no majority); majority side continues. On heal, minority rejoins.

## 15. Exercises

1. **Raft election simulation.** Simulate a 5-node Raft cluster: node 3 becomes candidate, requests votes. Which nodes grant? What if node 3's log is stale? Show the RequestVote decision logic.

2. **Paxos proposer conflict.** Two proposers send `prepare(5)` and `prepare(6)` concurrently. Acceptor receives both. What happens? How does phase 2 resolve?

3. **Log divergence.** Leader in term 3 has entries `[1:A, 2:B, 3:C]`; follower has `[1:A, 2:B', 3:D]` (diverged at index 2). Leader sends AppendEntries with `prevLogIndex=2, prevLogTerm=2`. What does follower do? How does leader fix divergence?

4. **Membership change.** Using joint consensus, add node D to a 3-node cluster {A,B,C}. Show the configuration entries and when each takes effect.

5. **FLP intuition.** Explain why randomized election timeouts make Raft terminate with probability 1 despite FLP: what's the probability of no leader after $k$ rounds?

## 16. Further Reading

- Ongaro & Ousterhout, "In Search of an Understandable Consensus Algorithm" (USENIX ATC 2014) — the Raft paper.
- Ongaro, "Consensus: Bridging Theory and Practice" (PhD dissertation 2014) — comprehensive Raft treatment.
- Lamport, "The Part-Time Parliament" (ACM TOCS 1998) — original Paxos.
- Lamport, "Paxos Made Simple" (ACM SIGACT 2001) — simplified explanation.
- Howard et al., "Flexible Paxos" (PODC 2016) — quorum flexibility.
- Castro & Liskov, "Practical Byzantine Fault Tolerance" (OSDI 1999) — PBFT.

## 17. Consensus Anti-Patterns and Pitfalls

- **Treating consensus as a database**: using Raft/Paxos for high-throughput data; consensus is for coordination metadata, not data storage. Fix: use real database for data; consensus for config/locks/leader election.
- **Ignoring leader bottleneck**: single Raft group = single leader = throughput limit. Fix: partition data into ranges (multi-Raft) or use sharded consensus.
- **Wrong quorum size**: using even-sized clusters (4 nodes) → split-brain risk. Fix: always odd (3, 5, 7); tolerate (n-1)/2 failures.
- **No pre-vote**: leader partitioned but alive; on heal, disruptive election. Fix: enable pre-vote (etcd, Consul) to prevent unnecessary elections.
- **Ignoring disk fsync**: slow disk → slow Raft commits → cluster instability. Fix: monitor fsync latency; use SSDs; alert on slow applies.
- **Overly aggressive timeouts**: election timeout too short → frequent elections; too long → slow failover. Fix: tune based on network latency; typical 150–300ms.
- **No joint consensus for membership**: adding/removing nodes without joint consensus → split-brain. Fix: use joint consensus or single-server changes carefully.
- **Assuming synchronous**: Raft assumes partial synchrony; if network is truly asynchronous, FLP applies. Fix: understand your network's timing guarantees.
