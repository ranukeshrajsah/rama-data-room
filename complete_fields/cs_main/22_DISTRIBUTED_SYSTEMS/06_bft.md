---
id: ds-06-bft
title: "Byzantine Fault Tolerance"
domain: distributed-systems
subdomain: theory
description: "Byzantine fault tolerance (BFT): consensus and replication in the presence of arbitrary (potentially malicious) node failures. Covers the Byzantine generals problem, PBFT and its successors, quorum systems, cryptographic techniques, blockchain applications, and the trade-offs between BFT and crash fault tolerance."
abstract: "This treatise examines Byzantine fault tolerance—the ability of distributed systems to tolerate nodes that behave arbitrarily, including maliciously. It presents the Byzantine generals problem (Lamport, Shostak, Pease 1982) and proves that oral messages require 3f+1 nodes to tolerate f Byzantine faults. It develops PBFT (Castro & Liskov 1999)—the practical algorithm using three phases, cryptographic signatures, and view changes. It covers subsequent improvements (SBFT, HotStuff, Tendermint, HoneyBadger), quorum systems, and applications in blockchains and multi-party computation. It discusses the performance costs of BFT versus crash fault tolerance and when BFT is necessary."
keywords: [Byzantine fault tolerance, BFT, PBFT, Byzantine generals, blockchain, quorum, malicious faults]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Lamport, Shostak, Pease — 'The Byzantine Generals Problem', ACM TOPLAS 1982"
  - "Castro & Liskov — 'Practical Byzantine Fault Tolerance', OSDI 1999"
  - "Castro & Liskov — 'Practical Byzantine Fault Tolerance and Proactive Recovery', ACM TOCS 2002"
  - "yin2019hotstuff; Buchman — 'Tendermint: Consensus Without Mining', 2016"
evidence_class: mathematically_proven
related: [ds-05-consensus, ds-01-foundations]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/06_bft.md
document_type: document
last_reviewed: 2026-11-25
---

# Byzantine Fault Tolerance

## 1. The Byzantine Generals Problem

Introduced by Lamport, Shostak, and Pease (1982): several divisions of the Byzantine army are camped around an enemy city. Each division has a commanding general who must decide whether to attack or retreat. The generals communicate only by messenger. Some generals may be traitors who send inconsistent messages.

The problem: **how can the loyal generals reach agreement despite traitors?**

Key results:
- **Oral messages** (no signatures): require $n \geq 3f+1$ generals to tolerate $f$ traitors.
- **Signed messages**: require $n \geq f+2$ generals.
- **Synchronous vs asynchronous**: synchronous allows simpler solutions; asynchronous is harder.

## 2. Crash vs Byzantine Faults

**Crash fault tolerance (CFT)**: nodes fail by stopping; assume they don't send wrong messages. Paxos, Raft handle this. Tolerate $f$ failures with $2f+1$ nodes (majority).

**Byzantine fault tolerance (BFT)**: nodes may send arbitrary messages—wrong, inconsistent, or malicious. Require $3f+1$ nodes to tolerate $f$ Byzantine faults. Significantly more complex and expensive.

When is BFT needed?
- **Untrusted participants**: blockchains, multi-party computation, cross-organizational systems.
- **Safety-critical systems**: aerospace, nuclear, where bugs can cause arbitrary behavior.
- **Security**: compromised nodes must not corrupt the system.

For most internal systems with trusted nodes, CFT suffices.

## 3. PBFT: Practical Byzantine Fault Tolerance

Castro & Liskov (1999) introduced PBFT, the first efficient BFT algorithm for practical systems.

### 3.1 Assumptions

- **Partial synchrony**: there exists a bound after which messages arrive within known time.
- **Cryptographic signatures**: unforgeable, verifiable signatures on messages.
- **$3f+1$ replicas**: tolerate $f$ Byzantine faults.

### 3.2 Protocol

Three phases for each request:

**Pre-prepare**: primary (leader) broadcasts request to backups.

**Prepare**: backups broadcast prepare messages; wait for $2f$ matching prepares from different backups (plus primary's pre-prepare).

**Commit**: backups broadcast commit messages; wait for $2f$ matching commits. Then execute and reply.

**Reply**: client waits for $f+1$ matching replies (out of $3f+1$).

### 3.3 View Changes

If primary fails or is suspected Byzantine, backups trigger **view change**: elect new primary for next view. New primary collects prepared requests from $2f+1$ replicas and re-proposes them.

### 3.4 Performance

- **Throughput**: ~1K–10K tx/sec (signature verification is bottleneck).
- **Latency**: ~3 network round-trips; ~10–100ms.
- **Scalability**: $O(n^2)$ message complexity; practical for $n \leq 20$–$100$.

### 3.5 Optimizations

- **Batching**: process multiple requests per consensus instance.
- **Pipelining**: overlap phases for consecutive requests.
- **Threshold signatures**: reduce signature verification overhead.
- **Parallel execution**: execute non-conflicting requests concurrently.

## 4. Subsequent BFT Protocols

### 4.1 SBFT (Scalable BFT)

- **Collectors**: reduce message complexity from $O(n^2)$ to $O(n)$.
- **Fast path**: optimistic execution with $3f+1$ replicas; fallback to PBFT on failure.
- **Use**: Hyperledger Fabric.

### 4.2 HotStuff

- **Linear communication**: $O(n)$ messages per consensus; scalable to hundreds of replicas.
- **Chained consensus**: pipelined leader-driven; used in Libra/Diem.
- **Pacemaker**: separate role for view changes.

### 4.3 Tendermint

- **Simplified BFT**: for blockchains; proposer-driven; prevotes/precommits.
- **Instant finality**: committed blocks are final (no forks).
- **Use**: Cosmos SDK, many blockchains.

### 4.4 HoneyBadger

- **Asynchronous BFT**: no timing assumptions; reliable broadcast + atomic broadcast.
- **Performance**: ~100K tx/sec theoretical; complex.
- **Use**: research; some blockchain projects.

## 5. Quorum Systems

BFT uses quorums (subsets of nodes) to ensure safety:

- **PBFT**: $2f+1$ out of $3f+1$ for prepare/commit; $f+1$ for reply.
- **Intersection property**: any two quorums intersect in at least one honest node.
- **Flexible quorums**: different sizes for different phases (like Flexible Paxos).

## 6. Cryptographic Techniques

BFT relies heavily on cryptography:

- **Digital signatures**: authenticate messages; prevent forgery.
- **Threshold signatures**: $k$-of-$n$ signatures; reduce verification overhead.
- **Message authentication codes (MACs**: symmetric; faster but require shared keys.
- **Verifiable random functions (VRF)**: for leader election without bias.

## 7. Applications

### 7.1 Blockchains

- **Bitcoin**: proof-of-work (not BFT); probabilistic finality.
- **Ethereum**: proof-of-work → proof-of-stake (Gaspar, LMD-GHOST + Casper FFG).
- **Hyperledger Fabric**: PBFT/SBFT for permissioned chains.
- **Cosmos/Tendermint**: BFT for proof-of-stake chains.

### 7.2 Multi-Party Computation

- **Secret sharing**: Shamir's scheme; tolerate $f$ dishonest parties with $2f+1$.
- **MPC protocols**: BGW, GMW; compute on encrypted/shared data.

### 7.3 Safety-Critical Systems

- **Aircraft, nuclear**: Byzantine faults from bugs; BFT for redundant controllers.
- **Military**: Byzantine generals problem origin.

## 8. Performance Comparison

| Protocol | Fault Model | Nodes | Throughput | Latency |
|---|---|---|---|---|
| Paxos/Raft | Crash | $2f+1$ | ~10K–100K ops/sec | ~1–5ms |
| PBFT | Byzantine | $3f+1$ | ~1K–10K tx/sec | ~10–100ms |
| SBFT | Byzantine | $3f+1$ | ~10K–100K tx/sec | ~10–50ms |
| HotStuff | Byzantine | $3f+1$ | ~10K–100K tx/sec | ~10–50ms |
| Tendermint | Byzantine | $3f+1$ | ~1K–10K tx/sec | ~1–3s (block time) |

BFT is 10–100× more expensive than CFT due to cryptographic operations and higher replication factor.

## 9. When to Use BFT

- **Untrusted environment**: blockchains, multi-party systems.
- **Safety-critical**: where bugs can cause arbitrary behavior.
- **High assurance**: where compromise must not corrupt state.

For most internal systems with trusted nodes, CFT (Paxos/Raft) is sufficient and much cheaper.

## 10. Summary

Byzantine fault tolerance extends distributed consensus to handle arbitrary (malicious) failures. The Byzantine generals problem established the $3f+1$ bound; PBFT made it practical; subsequent protocols (SBFT, HotStuff, Tendermint) improved scalability and performance. BFT is essential for blockchains and untrusted environments but expensive for trusted systems. Understanding BFT is understanding the limits of trust in distributed systems—and how to build systems that don't require it.

## 11. The Byzantine Generals Problem: Formal Analysis

### 11.1 Problem Statement

$n$ generals must agree on attack or retreat. Communication via messengers that may be intercepted or altered. Up to $f$ generals are traitors who may send inconsistent messages. Goal: all loyal generals obey the same order.

**Oral messages** (no signatures): traitors can impersonate any general, so a loyal general can't distinguish "general A says attack" from "traitor pretending to be A." This requires $n \geq 3f+1$.

**Proof of lower bound** ($n \geq 3f+1$): Suppose $n \leq 3f$. Partition generals into three groups: $A$ (loyal, $f$), $B$ (traitor, $f$), $C$ (loyal, $f$). If $A$ and $C$ can't distinguish whether $B$ is loyal or traitor, they must reach same decision. But $B$ can send "attack" to $A$ and "retreat" to $C$, causing $A$ and $C$ to disagree. Contradiction. Hence $n > 3f$, i.e., $n \geq 3f+1$.

**Signed messages**: unforgeable signatures let loyal generals verify message origin. Then $n \geq f+2$ suffices: one loyal general plus $f$ traitors can still form a quorum.

### 11.2 Oral Message Algorithm (Lamport-Shostak-Pease)

The recursive algorithm for $n \geq 3f+1$:

```
ByzantineAgreement(n, f, x, i):
  if f == 0: return x
  else:
    for each general j in 1..n:
      v_j = ByzantineAgreement(n-1, f-1, x_j, i)
      // where x_j is what j sent to i
    return majority(v_1, ..., v_n)
```

Each general acts as coordinator for a sub-protocol among $n-1$ generals with $f-1$ traitors. The recursion depth is $f$. Exponential message complexity $O(n^f)$—fine for theory, impractical for real systems.

### 11.3 Signed Message Algorithm

With signatures, simpler: each general signs messages; traitors can't forge signatures. Algorithm: commander sends signed value to all; each general relays to all others; each takes majority of signed values. Requires $n \geq f+2$ and $O(n^2)$ messages.

## 12. PBFT Deep Dive

### 12.1 The Three-Phase Protocol

PBFT replicates a state machine across $3f+1$ replicas. One is **primary** (leader), others **backups**. Each request goes through:

**Pre-prepare**: primary broadcasts `pre-prepare(request)` to all backups.

**Prepare**: each backup broadcasts `prepare(request)` to all others. A replica accepts when it has $2f$ matching prepares from different backups (plus primary's pre-prepare = $2f+1$ total).

**Commit**: each backup broadcasts `commit(request)`. A replica accepts when it has $2f$ matching commits. Then executes and sends reply.

**Reply**: client waits for $f+1$ matching replies from different replicas.

Why $2f+1$ for prepare/commit? Two quorums of $2f+1$ out of $3f+1$ intersect in at least $f+1$ nodes; at most $f$ are Byzantine, so at least one honest node sees both quorums, ensuring consistency.

### 12.2 View Changes

If primary fails or is suspected Byzantine (doesn't pre-prepare, sends conflicting requests), backups trigger **view change**:

1. Backup sends `view-change(newView, lastStableCheckpoint, preparedRequests)` to all.
2. New primary collects $2f+1$ view-change messages.
3. New primary sends `new-view(newView, preparedRequests)` to all.
4. Replicas accept new-view and resume normal operation.

View changes ensure liveness: even if primary is Byzantine, system elects new leader after timeout.

### 12.3 PBFT Optimizations

- **Batching**: process multiple requests per consensus instance; amortizes signature verification.
- **Pipelining**: overlap phases for consecutive requests; throughput approaches $O(1)$ RTT per request.
- **Threshold signatures**: $k$-of-$n$ signature; one signature represents $k$ signers; reduces verification from $O(n)$ to $O(1)$.
- **Parallel execution**: execute non-conflicting requests concurrently (like multi-threaded state machine).

### 12.4 PBFT Performance

- **Throughput**: ~1K–10K tx/sec (signature verification bottleneck).
- **Latency**: ~3 RTT; ~10–100ms.
- **Scalability**: $O(n^2)$ message complexity; practical for $n \leq 20$–$100$.

## 13. Modern BFT Protocols

### 13.1 HotStuff (Yin et al., 2019)

Linear communication complexity ($O(n)$ vs PBFT's $O(n^2)$): leader aggregates votes; followers send to leader only, not each other. Enables scaling to hundreds of replicas. Chained consensus: pipelined phases; each block extends previous. Used in Diem/Libra, Aptos, Sui.

### 13.2 Tendermint (Buchman, 2016)

Simplified BFT for blockchains: proposer-driven; validators prevote/precommit; two-thirds majority commits. Instant finality: committed blocks are final, no forks. Used in Cosmos SDK, Terra, Injective.

### 13.3 HoneyBadger (Miller et al., 2016)

Asynchronous BFT: no timing assumptions; uses reliable broadcast + atomic broadcast. Theoretical ~100K tx/sec; complex; used in some research blockchains.

### 13.4 SBFT (Gueta et al., 2019)

Scalable BFT: collectors reduce message complexity; fast path optimistic execution; fallback to PBFT. Used in Hyperledger Fabric.

### 13.5 Proof-of-Stake BFT

Modern blockchains use BFT variants for proof-of-stake: Ethereum's Gaspar (LMD-GHOST + Casper FFG), Algorand's cryptographic sortition, Avalanche's Snowman consensus. These achieve BFT safety with economic finality.

## 14. Quorum Systems and Intersection

### 14.1 Quorum Intersection Property

For BFT safety, any two quorums must intersect in at least $f+1$ nodes (guaranteeing one honest node). With $n = 3f+1$ and quorum size $2f+1$:

$$|Q_1 \cap Q_2| \geq 2(2f+1) - (3f+1) = f+1$$

At most $f$ nodes are Byzantine, so at least one honest node is in every intersection. This honest node ensures consistency: if quorum $Q_1$ commits value $v$, quorum $Q_2$ must also commit $v$ (the honest node won't vote for conflicting values).

### 14.2 Flexible Quorums

Like Flexible Paxos, BFT protocols can use different quorum sizes for different phases. E.g., larger prepare quorum (more evidence) + smaller commit quorum (faster). Must maintain intersection property.

### 14.3 Quorum Systems Beyond Majority

Not all quorums are majorities: grid quorums, tree quorums, and other structures can reduce message complexity or improve availability. But majority quorums are simplest and most common.

## 15. Cryptographic Foundations

### 15.1 Digital Signatures

BFT requires unforgeable signatures: only the rightful signer can produce a valid signature; anyone can verify. Used for:

- **Message authentication**: prove message came from claimed sender.
- **Non-repudiation**: sender can't deny sending.
- **Byzantine detection**: conflicting signed messages prove equivocation.

Common schemes: ECDSA (Bitcoin), Ed25519 (fast, secure), BLS (aggregate signatures).

### 15.2 Threshold Signatures

$k$-of-$n$ threshold signatures: any $k$ signers can produce a signature valid for all $n$. Reduces verification overhead: instead of verifying $n$ signatures, verify one threshold signature. Used in HotStuff, modern BFT.

### 15.3 Verifiable Random Functions (VRF)

VRF: deterministic function with proof; only holder of secret key can compute output, but anyone can verify. Used for:

- **Leader election**: select leader without bias or collusion.
- **Lottery**: proof-of-stake validator selection.

Algorand uses VRF for cryptographic sortition.

## 16. When BFT Is Necessary

### 16.1 Untrusted Environments

- **Blockchains**: participants don't trust each other; BFT for consensus.
- **Multi-party computation**: parties may be dishonest; BFT for agreement.
- **Cross-organizational systems**: different companies; BFT for shared state.

### 16.2 Safety-Critical Systems

- **Aircraft, nuclear**: redundant controllers; Byzantine faults from bugs; BFT for agreement.
- **Military**: Byzantine generals problem origin.

### 16.3 High-Assurance Systems

- **Financial**: where compromise must not corrupt state.
- **Government**: where integrity is paramount.

### 16.4 When CFT Suffices

Most internal systems with trusted nodes (same organization, controlled infrastructure) don't need BFT. CFT (Paxos/Raft) is cheaper and simpler. BFT is for when you can't trust all nodes.

## 17. Exercises

1. **Byzantine generals simulation.** Simulate $n=4, f=1$: one traitor sends "attack" to generals 1,2 and "retreat" to general 3. Show why generals can't reach agreement. Then simulate $n=7, f=2$ with the oral message algorithm.

2. **PBFT quorum arithmetic.** For $n=4, f=1$: compute prepare quorum size, commit quorum size, reply quorum size. Verify intersection property.

3. **View change.** Primary is Byzantine and sends conflicting pre-prepares. Describe how backups detect this and trigger view change. What state must new primary collect?

4. **Threshold signature design.** Design a $2$-of-$3$ threshold signature scheme for PBFT: how do signers produce shares, how does verifier combine them?

5. **BFT vs CFT decision.** Your team is building a distributed database for a bank. Nodes are in the same datacenter, same organization. Do you need BFT? What if it's a blockchain for interbank settlement?

## 18. Further Reading

- Lamport, Shostak, Pease, "The Byzantine Generals Problem" (ACM TOPLAS 1982) — original paper.
- Castro & Liskov, "Practical Byzantine Fault Tolerance" (OSDI 1999) — PBFT.
- Castro & Liskov, "Practical Byzantine Fault Tolerance and Proactive Recovery" (ACM TOCS 2002) — PBFT with recovery.
- Yin et al., "HotStuff: BFT Consensus with Linearity and Responsiveness" (PODC 2019) — linear BFT.
- Buchman, "Tendermint: Consensus Without Mining" (2016) — Tendermint.
- Miller et al., "The Honey Badger of BFT Protocols" (CCS 2016) — asynchronous BFT.

## 19. Worked Example: PBFT Request Flow

**Scenario**: 4 replicas (n=4, f=1), primary P, backups B1, B2, B3. Client sends request `R`.

**Step-by-step**:

1. **Pre-prepare**: P broadcasts `pre-prepare(seq=1, digest=H(R), view=0)` to B1, B2, B3.

2. **Prepare**: each backup broadcasts `prepare(seq=1, digest=H(R), view=0)` to all others (including P). Each replica collects prepares:
   - B1 receives: pre-prepare from P, prepares from B2, B3 → 2f+1 = 3 matching → prepared.
   - B2, B3 similar.

3. **Commit**: each backup broadcasts `commit(seq=1, digest=H(R), view=0)`. Each replica collects commits:
   - B1 receives commits from B2, B3 → 2f = 2 matching commits + own = 3 → committed.
   - Executes R, sends reply to client.

4. **Reply**: client receives replies from B1, B2, B3 → f+1 = 2 matching → request accepted.

**View change scenario**: P crashes before pre-prepare. Backups timeout, broadcast `view-change(view=1)`. New primary P' (highest view) collects 2f+1 = 3 view-change messages, broadcasts `new-view(view=1, prepared=[...])`. Replicas accept, resume operation under new view.

## 20. BFT Performance Analysis

### 20.1 Message Complexity

- **PBFT**: $O(n^2)$ per request—each replica broadcasts to all others in prepare and commit phases.
- **HotStuff**: $O(n)$—leader aggregates; followers send to leader only.
- **Tendermint**: $O(n^2)$ for prevote/precommit but optimized for block production.

### 20.2 Cryptographic Overhead

- **Signature verification**: dominant cost; ECDSA ~50μs, Ed25519 ~30μs, BLS ~1ms (but aggregateable).
- **Threshold signatures**: reduce $O(n)$ verifications to $O(1)$; HotStuff uses this.
- **Batching**: verify one signature for batch of requests; amortizes cost.

### 20.3 Latency Breakdown

- **PBFT**: 3 RTT (pre-prepare → prepare → commit) + execution; ~10–100ms.
- **HotStuff**: 3 RTT but linear messages; similar latency, better throughput.
- **Tendermint**: 2 RTT for prevote/precommit + block time; ~1–3s for blockchain finality.

### 20.4 Throughput Comparison

| Protocol | Replicas | Throughput | Latency | Use case |
|---|---|---|---|---|
| PBFT | 4–16 | 1K–10K tx/s | 10–100ms | Permissioned chains |
| HotStuff | 4–100 | 10K–100K tx/s | 10–50ms | Libra, Aptos |
| Tendermint | 4–100 | 1K–10K tx/s | 1–3s | Cosmos chains |
| HoneyBadger | 4–100 | ~100K tx/s | variable | Research |

## 21. BFT in Blockchains

### 21.1 Permissioned vs Permissionless

- **Permissioned** (Hyperledger Fabric): known validators; PBFT/SBFT; high throughput, low latency.
- **Permissionless** (Ethereum, Cosmos): open participation; proof-of-stake BFT; economic finality.

### 21.2 Proof-of-Stake BFT

Modern PoS uses BFT for consensus:

- **Ethereum**: Gaspar protocol—LMD-GHOST fork choice + Casper FFG finality; validators vote on blocks.
- **Cosmos/Tendermint**: validators prevote/precommit; two-thirds majority commits.
- **Algorand**: cryptographic sortition; VRF for leader selection; BA* protocol.
- **Avalanche**: Snowman consensus; repeated subsampling; probabilistic finality.

### 21.3 Finality

BFT provides **instant finality**: once committed, block is final (no forks). This contrasts with proof-of-work's probabilistic finality (longer confirmations = more final). BFT finality enables faster transaction confirmation but requires validator set management.

## 22. BFT Anti-Patterns

- **Using BFT for trusted systems**: unnecessary complexity and cost; CFT (Paxos/Raft) suffices for internal systems.
- **Ignoring view change**: if primary fails, system stalls; must implement view change for liveness.
- **Weak cryptography**: using broken or weak signatures; BFT security depends on unforgeable signatures.
- **Too many replicas**: $O(n^2)$ message complexity limits scalability; use HotStuff or partitioning.
- **No proactive recovery**: Byzantine replicas can corrupt state over time; need proactive secret sharing and recovery.
- **Assuming synchronous**: PBFT assumes partial synchrony; in truly asynchronous systems, use HoneyBadger-style protocols.
