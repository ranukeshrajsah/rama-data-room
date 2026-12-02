---
id: os-016
title: Distributed Operating Systems
domain: operating_systems
subdomain: distributed_os
abstract: Operating systems that span multiple physical machines — distributed OS concepts, resource sharing, transparency, consistency, fault tolerance, and examples (Amoeba, Plan 9, Sprite, Windows clusters, Linux clusters).
keywords: [distributed OS, cluster, resource sharing, transparency, consistency, fault tolerance, Amoeba, Plan 9, Sprite, distributed computing]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Tanenbaum, Distributed Operating Systems", "Amoeba documentation", "Plan 9 documentation", "Sprite documentation"]
evidence_class: widely_accepted_practice
related: ["os-001", "os-014", "os-017"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/16_distributed_os.md
document_type: document
last_reviewed: 2026-11-25
---

# Distributed Operating Systems

## 1. Introduction

A distributed operating system (DOS) is an OS that spans multiple physical machines, presenting a unified system to users and applications. Unlike networked systems where each machine runs its own OS, a DOS provides a single system image: processes can run on any machine, files can be accessed from anywhere, and resources are shared transparently.

This treatise covers distributed OS concepts: resource sharing, transparency, consistency, fault tolerance, and examples. It builds on the OS foundations and virtualization treatises and complements the distributed systems treatise.

## 2. Distributed OS Concepts

### 2.1 Transparency

Transparency means hiding the distributed nature of the system. Types:

- **Location transparency**: users don't need to know where resources are located.
- **Migration transparency**: resources can move between machines without affecting users.
- **Replication transparency**: multiple copies of resources exist but users see one.
- **Concurrency transparency**: concurrent access to shared resources is handled transparently.
- **Failure transparency**: failures are handled without affecting users.

### 2.2 Resource sharing

Distributed OSes share resources across machines:

- **Processors**: distribute processes across machines for load balancing.
- **Memory**: share memory across machines (distributed shared memory).
- **Storage**: share files across machines (distributed file systems).
- **Devices**: share devices (printers, scanners) across machines.

### 2.3 Consistency

Shared resources must be consistent across machines. Consistency models:

- **Strong consistency**: all machines see the same data at the same time.
- **Eventual consistency**: machines eventually converge to the same state.
- **Causal consistency**: causally related operations are seen in order.

### 2.4 Fault tolerance

Distributed systems must tolerate failures: machine failures, network partitions, and software bugs. Techniques:

- **Replication**: multiple copies of data/processes.
- **Checkpointing**: save state for recovery.
- **Migration**: move processes away from failing machines.
- **Consensus**: agree on system state despite failures (Paxos, Raft).

## 3. Distributed OS Architecture

### 3.1 Client-server model

The most common distributed OS model: clients request services from servers. Servers provide services (file, print, compute); clients consume them. Examples: NFS, SMB, distributed databases.

### 3.2 Peer-to-peer model

All machines are equal; they share resources directly without a central server. Examples: distributed hash tables, BitTorrent.

### 3.3 Object-based model

Resources are objects with well-defined interfaces; objects can migrate between machines. Examples: CORBA, DCOM, Amoeba.

## 4. Distributed OS Examples

### 4.1 Amoeba

Amoeba is a distributed OS from Vrije Universiteit Amsterdam. It uses a microkernel architecture and object-based model. Processes, files, and devices are objects that can migrate between machines. Amoeba supports location transparency and fault tolerance.

### 4.2 Plan 9

Plan 9 is a distributed OS from Bell Labs. It presents everything as files: processes, network connections, devices, and files are all accessed through the file system. This provides a unified, elegant abstraction but requires significant changes to applications.

### 4.3 Sprite

Sprite is a distributed OS from UC Berkeley. It provides transparent process migration: processes can move between machines without the user knowing. Sprite uses a distributed file system and shared memory for transparency.

### 4.4 Windows clusters

Windows Server Failover Clustering provides high availability for Windows applications. It uses shared storage and automatic failover to provide fault tolerance.

### 4.5 Linux clusters

Linux clusters use tools like Linux-HA, Pacemaker, and Corosync for high availability. They're used for databases, web servers, and HPC.

## 5. Distributed File Systems

### 5.1 NFS (Network File System)

NFS allows machines to access remote files as if they were local. It's the most common distributed file system for Unix/Linux.

### 5.2 SMB/CIFS

SMB (Server Message Block) is the file sharing protocol for Windows. CIFS is the open-source implementation.

### 5.3 Distributed file systems

Distributed file systems like CephFS, GlusterFS, and HDFS provide scalable, fault-tolerant file storage across multiple machines.

## 6. Distributed Shared Memory

### 6.1 What is distributed shared memory?

Distributed shared memory (DSM) allows processes on different machines to share a common memory space. This provides the illusion of shared memory in a distributed system.

### 6.2 DSM implementations

- **Software DSM**: implemented in software (page migration, replication).
- **Hardware DSM**: implemented in hardware (cache coherence across machines).

### 6.3 DSM challenges

- **Consistency**: maintaining consistency across machines is expensive.
- **Performance**: network latency for remote memory access.
- **Scalability**: limited by network bandwidth and latency.

## 7. Modern Distributed Systems

### 7.1 Cloud computing

Cloud computing uses distributed systems for scalability and availability. AWS, Azure, and Google Cloud provide distributed storage, compute, and networking.

### 7.2 Kubernetes

Kubernetes orchestrates containers across clusters of machines. It provides scheduling, scaling, and fault tolerance for containerized applications.

### 7.3 Serverless computing

Serverless computing (AWS Lambda, Azure Functions) abstracts away servers entirely. Functions run on demand, and the platform handles scaling and fault tolerance.

## 8. Conclusion

Distributed operating systems span multiple physical machines, providing a unified system image for resource sharing, transparency, and fault tolerance. Understanding distributed OS concepts — transparency, consistency, fault tolerance — is essential for distributed systems design and cloud architecture. The treatises that follow examine OS families and other OS topics in detail.

## 9. Transparency Formalized: The Eight Goals

Section 2.1 listed five transparency types; the classic taxonomy (from Tanenbaum's distributed systems work) enumerates eight, and the distinctions matter:

| Transparency | Meaning | Example mechanism |
|---|---|---|
| Access | Uniform operations regardless of data representation/location | VFS, RPC stubs |
| Location | Users can't tell where resources live | DNS, directory services |
| Migration | Resources move without user awareness | Process migration, mobile agents |
| Relocation | Resources move *while in use* | Live migration, mobile IP |
| Replication | Multiple copies appear as one | RAID, CDN, replicated DB |
| Concurrency | Concurrent access handled transparently | Lock managers, OCC |
| Failure | Failures masked from users | Replication, failover, consensus |
| Performance | System adapts to load changes invisibly | Auto-scaling, work stealing |

The first four concern *hiding distribution*; the last four concern *hiding dynamics*. A system can achieve location transparency (NFS mounts look local) without achieving failure transparency (server crash = stale mount). DOSes aim for all eight; practical systems achieve subsets — which is why "the network is reliable" remains a fallacy in distributed design.

## 10. Distributed Shared Memory: Protocols and Costs

Section 6 introduced DSM; the coherence problem deserves precision. Two processes on different machines accessing "the same" memory page must agree on which copy is current — the same problem cache coherence solves within a chip, now across a network with microsecond-to-millisecond latencies instead of nanoseconds.

### 10.1 Software DSM (page-based)

The canonical design (Li & Hudak, 1989): each machine's memory is divided into pages; a page has a **home node** (owner) plus optional replicas. On a write miss, the faulting node sends an invalidation message to all holders; on a read miss, it fetches the page from the home node. This is essentially cache coherence with messages replacing snoop buses.

Protocol states per page: `Read-Only` (shared, many holders), `Read-Write` (exclusive, one holder = owner), `Invalid`. Transitions:

- Read miss on Invalid → request page from home; home grants Read-Only to requester (and any existing Read-Only holders keep theirs).
- Write miss → request write; home invalidates all Read-Only holders, grants Read-Write to requester.
- Release/writeback → dirty page returns to home, state resets.

Costs: every page fault costs a network round-trip (~50–500 µs LAN); thrashing occurs when two nodes write the same page alternately (the "ping-pong" problem). False sharing — two variables in the same page written by different nodes — causes unnecessary invalidations, same as in SMP caches.

### 10.2 Hardware DSM and modern descendants

Hardware-coherent DSM across machines exists in research systems (Stanford's FLASH, SGI's Origin) but never displaced software approaches commercially. Modern equivalents: **RDMA** (remote direct memory access — NICs read/write remote memory without CPU involvement, used by MPI, Redis, SAP HANA) and **CXL** (Compute Express Link — cache-coherent interconnect between CPUs and memory expanders/GPUs over PCIe, blurring the node boundary). These don't provide full DSM semantics but deliver the performance primitive that makes distributed shared-state systems viable.

## 11. Consensus: The Foundation of Distributed OS Services

Section 2.4 named consensus; the algorithms deserve treatment because every replicated service (etcd, Consul, ZooKeeper, Kubernetes state) depends on them.

### 11.1 The problem

Nodes must agree on a value despite crashes and network partitions. Requirements: **agreement** (all correct nodes decide the same value), **validity** (decided value was proposed by someone), **termination** (every correct node eventually decides). FLP impossibility (Fischer, Lynch, Paterson 1985) proves no deterministic algorithm guarantees termination in a fully async system with even one crash — real algorithms use timeouts/randomization to get probabilistic termination.

### 11.2 Paxos and Raft

**Paxos** (Lamport) uses proposer/acceptor roles: a value is chosen when a majority of acceptors accept it; numbered proposals with `n`/`n+1` phases ensure safety. Elegant but notoriously hard to implement correctly.

**Raft** (Ongaro & Ousterhout) decomposes consensus into understandable pieces: **leader election** (term numbers + randomized timeouts), **log replication** (leader appends entries, followers replicate, commit on majority), **safety** (election restriction ensures committed entries survive). Raft's clarity made it the default for etcd, Consul, TiKV — and Kubernetes' own state coordination.

### 11.3 Where consensus appears in OS services

- **etcd**: Raft-replicated key-value store backing Kubernetes' control plane — the canonical "distributed OS service."
- **Distributed locks**: etcd/ZooKeeper `Lock` primitives serialize access to shared resources.
- **Membership**: failure detectors (phi accrual, SWIM gossip) feed consensus to decide who's alive.
- **Configuration**: consensus-replicated config stores replace NFS-shared `/etc` in clusters.

## 12. Failure Models and Detection

Distributed fault tolerance requires knowing what "failure" means:

- **Crash failure**: node stops; detectable via heartbeat timeout (but timeouts can't distinguish crash from slow network — the **FLP/ambiguity problem**).
- **Omission failure**: node drops messages.
- **Byzantine failure**: node behaves arbitrarily/maliciously — requires 3f+1 replicas for consensus (vs. 2f+1 for crash faults) and is mostly irrelevant for trusted clusters but central to blockchains.
- **Network partition**: the hardest case — nodes can't distinguish "peer crashed" from "network split me off." CAP theorem (Brewer, formalized by Gilbert & Lynch): during a partition, choose **C**onsistency or **A**vailability, not both. Most systems choose availability with eventual consistency (AP); financial systems choose consistency (CP) and refuse writes during partitions.

**Failure detectors**: heartbeat + timeout is the naive approach; the **phi accrual failure detector** (Cassandra, Akka) outputs a suspicion *level* 0..1 rather than a binary verdict, letting applications weigh evidence. SWIM (Scalable Weakly-consistent Infection-style Membership) uses gossip + indirect pings to detect failures in O(log n) messages.

## 13. Process Migration: The Hardest Transparency

Section 2 promised migration transparency; delivering it is genuinely hard:

- **What must move**: address space (memory pages), process state (registers, open files, IPC connections), and identity (credentials, capabilities). Checkpoint/restore (CRIU on Linux) serializes all of this to disk or streams it to a peer.
- **The hard parts**: open sockets can't just move (the peer holds the old endpoint — requires TCP connection migration or proxying); kernel state (signal handlers, timers, namespaces) must be reconstructed; GPU state and kernel-bypass networking (DPDK, RDMA connections) resist migration entirely.
- **Why bother**: load balancing, evacuating failing hosts, energy-aware scheduling (move VMs to consolidate), and live upgrades. VMware vMotion, Kubernetes pod rescheduling, and CRIU-based container migration all implement variants — with different points on the "what can migrate" spectrum.

## 14. Worked Example: etcd Raft Election

Three-node etcd cluster, leader dies:

1. Followers stop receiving heartbeats; after randomized election timeout (150–300 ms), the first to expire increments its **term** and becomes candidate, requesting votes.
2. Candidates need majority (2 of 3) votes; a node grants its vote if the candidate's log is at least as up-to-date (higher term, or same term + longer log).
3. Winner becomes leader, appends a no-op entry to commit, resumes replication.
4. If a partition isolates the old leader, it steps down when it sees a higher term — preventing split-brain (two leaders) because a candidate can't win without majority, and majorities intersect.

Total failover: typically < 1 second — which is why etcd is acceptable for Kubernetes' control plane despite being "just" a replicated state machine.

## 15. Distributed File Systems: Design Space

Section 5 named NFS/SMB/CephFS; the design dimensions explain their differences:

- **Consistency model**: NFSv3 is close-to-open (attributes cached until file close — weak); NFSv4 adds delegations and stronger caching; CephFS provides POSIX-ish semantics via MDS+OSD architecture with capabilities; HDFS sacrifices POSIX (no random writes, append-only) for throughput.
- **Metadata architecture**: central MDS (CephFS, HDFS NameNode — single point of failure mitigated by HA pairs or federation), distributed metadata (GlusterFS, some Ceph configs), or replicated metadata (WAFL-style).
- **Data path**: direct client→storage (Ceph: clients talk to OSDs via librados; HDFS: clients talk to DataNodes) vs. server-mediated (NFS: server proxies all I/O — bottleneck but simple).
- **Replication vs erasure coding**: 3× replication (simple, 200% overhead) vs. Reed-Solomon 4+2 (50% overhead, higher CPU) — the standard cloud trade-off.

## 16. Single System Image: What Remains Unsolved

The DOS ideal — one machine's worth of services spread over many — collides with physics at several points:

- **Memory**: true shared memory across machines costs network latency per access; DSM works for coarse-grained sharing but not pointer-heavy workloads.
- **Scheduling**: global scheduling across machines needs perfect load information; network delay makes " instantaneous" impossible — practical systems use partitioned scheduling (static assignment) or market-based allocation.
- **Time**: no globally consistent clock — NTP gives ~ms accuracy, PTP ~µs; distributed transactions need either synchronized clocks (Spanner's TrueTime) or coordination protocols.
- **Identity**: a process must have one identity across machines — Kerberos/LDAP provide authentication, but capability migration and delegated credentials remain hard.

This is why "distributed OS" as a unified product never displaced networked OSes: the transparency goals are asymptotically expensive, and the industry converged on explicit distribution (microservices, distributed databases) where programmers see the network and design for it — trading transparency for predictability.

## 17. Distributed Scheduling and Work Stealing

Section 3 covered models; the scheduling problem deserves its own treatment because it's where DOS theory meets practice. In a cluster, each node runs a local scheduler; the question is how work gets placed:

- **Static partitioning**: assign processes/VMs to nodes at deploy time — simple, predictable, but load imbalance is permanent until manual intervention.
- **Work stealing**: idle nodes pull tasks from busy neighbors' queues — the standard in Cilk/Go runtime and MPI implementations; near-optimal for fine-grained tasks, poor for long-running jobs.
- **Global queues**: a centralized scheduler sees all work — optimal placement but a bottleneck and single point of failure.
- **Market/economic**: nodes bid for tasks — used in some grid systems (Condor, BOINC); emergent load balancing without central coordination.
- **Kubernetes model**: the scheduler assigns pods to nodes based on resource requests, affinity/anti-affinity, taints/tolerations, and predicates; once placed, kubelet manages them locally — a hybrid of static assignment with centralized optimization.

The fundamental tension: centralized schedulers see everything but scale poorly and fail centrally; distributed schedulers scale but make locally-greedy decisions that can be globally suboptimal. Modern clusters accept imperfection — a pod placed on a 90%-full node still runs, just slower — because perfect scheduling is less valuable than availability.

## 18. Case Study: From Amoeba to Kubernetes

The historical arc is instructive. Amoeba (1990s) and Plan 9 pursued the single-system-image ideal aggressively — objects that migrate, everything-as-files — and demonstrated the concepts but lost to networked Unix because the transparency costs exceeded the benefits for most workloads. Sprite showed process migration working but remained a research system. What "won" was a different architecture: keep OSes local and networked, expose distribution explicitly through protocols (NFS, RPC, later HTTP/gRPC), and let middleware (databases, message queues, Kubernetes) provide the coordination services that DOSes tried to build into the OS itself.

The modern stack is arguably a distributed OS in disguise: Kubernetes provides process scheduling and service discovery across machines, etcd provides replicated state, CNI/Ceph/CSI provide networked I/O, and service meshes add cross-cutting concerns — but every layer is explicit about the network rather than hiding it. The lesson the DOS era taught the industry: transparency is valuable up to the point where debugging, performance tuning, and failure analysis require visibility into the distribution — and real systems almost always need that visibility eventually.

## 19. Exercises

1. **DSM ping-pong.** Two nodes alternately write to the same 4 KiB page every 1 ms over a 100 µs-RTT network. Compute the effective write bandwidth vs. local memory and explain why page size matters.
2. **CAP choice.** A distributed KV store for a shopping cart chooses AP; a bank ledger chooses CP. For each, state what users observe during a partition and which consistency model (strong/eventual/causal) applies.
3. **Raft safety.** In a 5-node cluster, terms 3 and 4 both had candidates. Explain why a node can't vote twice in the same term and how log-matching preserves committed entries across leader changes.
4. **FLP impossibility.** State the FLP result precisely: what assumptions (async, deterministic, ≥1 crash) make consensus impossible, and how Raft escapes it (randomized timeouts = probabilistic termination).
5. **Migration feasibility.** List which of these can migrate with CRIU: a process with an open TCP connection, a process using `memfd` shared memory, a process with an io_uring registered buffer, a process with a GPU context. Explain each.
6. **Transparency audit.** For NFS, rate each of the eight transparencies achieved/partial/not-achieved and justify with a concrete scenario.

## 20. Further Reading

- Tanenbaum & van Steen, *Distributed Systems* — the standard textbook (transparency, consistency, consensus chapters).
- Ongaro's Raft dissertation and `raft.github.io` — the clearest consensus treatment.
- Li & Hudak, "Memory Coherence in Shared Virtual Memory Systems" (1989) — foundational DSM paper.
- Gilbert & Lynch, "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services" (2002) — CAP formalization.
- Corbett et al., "Spanner: Google's Globally-Distributed Database" (OSDI 2012) — TrueTime and external consistency.
- Kubernetes/etcd documentation — production distributed-OS service design.
