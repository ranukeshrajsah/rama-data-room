---
id: ds-04-coordination
title: "Coordination Services: ZooKeeper, etcd, and Consul"
domain: distributed-systems
subdomain: coordination
description: "Distributed coordination services that provide shared state, leader election, and configuration management: Apache ZooKeeper (Paxos-based, hierarchical znodes), etcd (Raft-based, key-value store for Kubernetes), and Consul (service discovery + KV + health checks). Covers their architectures, consistency guarantees, use cases, and how they enable higher-level distributed systems."
abstract: "This treatise examines distributed coordination services—small, highly-available systems that provide shared state for larger distributed systems. It develops ZooKeeper's architecture (ensemble, znodes, watches, ephemeral nodes, sequential nodes), its Paxos-based consistency, and use cases (leader election, configuration, naming). It covers etcd's Raft-based design, MVCC storage, watch mechanism, and role as Kubernetes' backing store. It examines Consul's service discovery, health checking, KV store, and gossip-based architecture. It discusses failure modes, performance characteristics, and the CAP trade-offs each makes."
keywords: [ZooKeeper, etcd, Consul, coordination, leader election, service discovery, Raft, Paxos, configuration]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Hunt, Konar, Junqueira, Reed — 'ZooKeeper: Wait-free Coordination for Internet-scale Systems', USENIX ATC 2010"
  - "etcd documentation; CoreOS etcd paper"
  - "HashiCorp Consul documentation"
  - "Kleppmann — 'Designing Data-Intensive Applications', Ch. 5"
evidence_class: widely_accepted_practice
related: [ds-05-consensus, ds-09-replication, ds-12-fault-tolerance]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/04_coordination.md
document_type: document
last_reviewed: 2026-11-25
---

# Coordination Services: ZooKeeper, etcd, and Consul

## 1. The Coordination Problem

Distributed systems need shared state for:
- **Leader election**: choose one node to coordinate.
- **Configuration**: distribute settings to all nodes.
- **Naming**: map logical names to physical locations.
- **Locks**: mutual exclusion across nodes.
- **Barriers**: synchronize nodes at checkpoints.

Building this from scratch is hard; coordination services provide it as a managed primitive.

## 2. Apache ZooKeeper

ZooKeeper is a centralized service for maintaining configuration information, naming, and synchronization in distributed systems. It uses a hierarchical namespace similar to a filesystem.

### 2.1 Architecture

- **Ensemble**: cluster of ZooKeeper servers (odd number: 1, 3, 5, 7).
- **Leader/Follower**: one leader handles writes; followers serve reads; leader election via Zab (ZooKeeper Atomic Broadcast, Paxos-like).
- **Znode**: node in the hierarchy; can be persistent or ephemeral; can have children.
- **Watch**: client sets watch on znode; notified on change.

### 2.2 Data Model

```
/zookeeper/quota
/myapp/config/database
/myapp/leader
/myapp/workers/worker-1
/myapp/locks/lock-1
```

- **Persistent znode**: exists until deleted.
- **Ephemeral znode**: deleted when client session ends—used for leader election (leader's znode is ephemeral; if leader dies, znode disappears).
- **Sequential znode**: name gets monotonically increasing suffix—used for FIFO locks and queues.

### 2.3 Operations

- **create(path, data, flags)**: create znode.
- **getData(path)**: read data.
- **setData(path, data)**: write data.
- **delete(path)**: delete znode.
- **exists(path)**: check existence, set watch.
- **getChildren(path)**: list children.
- **multi**: atomic batch of operations.

### 2.4 Consistency

ZooKeeper provides **linearizable writes** and **sequential consistency** for reads (or linearizable reads with `sync`). All writes go through leader; followers replicate via Zab. Guarantees:
- **Atomicity**: operations are atomic.
- **Consistency**: clients see same view (with sync).
- **Isolation**: operations appear sequential.
- **Durability**: committed writes persist.

### 2.5 Use Cases

- **Leader election**: create ephemeral sequential znode; lowest sequence number is leader; watch predecessor for failover.
- **Configuration**: store config in znodes; clients watch for changes.
- **Naming**: map service names to addresses.
- **Distributed locks**: create sequential ephemeral znodes; lowest is lock holder; release on completion or session end.
- **Barriers**: count children of barrier znode; proceed when all arrived.

### 2.6 Performance

- Reads: ~10K–100K ops/sec (served by followers).
- Writes: ~1K–10K ops/sec (through leader).
- Latency: ~1–10ms within datacenter.

Not for high-throughput data storage; designed for coordination metadata.

## 3. etcd

etcd is a distributed, consistent key-value store for configuration data and service discovery, designed to be simple, secure, and reliable. It's the backing store for Kubernetes.

### 3.1 Architecture

- **Raft consensus**: leader election, log replication (see treatise 05).
- **MVCC storage**: multi-version concurrency control; key→value with revisions.
- **Watch**: clients watch keys for changes; long-polling.
- **Lease**: time-bound keys; auto-expire if not renewed—used for leader election.

### 3.2 Data Model

Simple key-value: keys are hierarchical paths (`/registry/services/web/instance1`), values are arbitrary bytes (often JSON/protobuf).

### 3.3 Operations

- **put(key, value, options)**: options include lease, prev_kv (for CAS).
- **get(key, options)**: read; can get prefix, range, revision.
- **delete(key)**: delete; can delete range.
- **txn(ops)**: atomic compare-and-swap or multi-operation transaction.
- **watch(key)**: stream of events on key changes.

### 3.4 Consistency

- **Linearizable**: default for reads/writes (quorum read/write).
- **Serializable**: transactions provide serializable isolation.
- **Sequential**: for watches.

### 3.5 Use Cases

- **Kubernetes state**: all cluster state stored in etcd; API server reads/writes etcd.
- **Service discovery**: register services; clients watch for changes.
- **Leader election**: create key with lease; lowest lease ID is leader.
- **Configuration**: store config; watch for updates.
- **Distributed locks**: create key with lease; lowest key is holder.

### 3.6 Performance

- Writes: ~10K–50K ops/sec (Raft replication).
- Reads: ~100K+ ops/sec (can serve from followers with serializable reads).
- Latency: ~1–5ms within datacenter.

## 4. Consul

Consul is a service mesh and service discovery solution with KV store, health checking, and secure service-to-service communication.

### 4.1 Architecture

- **Server agents**: run on dedicated nodes; participate in Raft consensus; store state.
- **Client agents**: run on each node; forward requests to servers; cache responses.
- **Gossip protocol**: SWIM-based; disseminates membership, health, and KV updates.
- **WAN federation**: multiple datacenters federated via WAN gossip.

### 4.2 Features

- **Service discovery**: register services with health checks; DNS or HTTP API for lookup.
- **Health checking**: HTTP, TCP, gRPC, script-based; nodes marked unhealthy automatically.
- **KV store**: hierarchical key-value; sessions for locks.
- **ACLs**: fine-grained access control.
- **Connect**: service mesh with mTLS; intentions for authorization.

### 4.3 Consistency

- **Strongly consistent**: KV writes via Raft; reads can be stale (eventual) or consistent (`?consistent` parameter).
- **Session-based locks**: create session; acquire lock; session invalidation releases lock.

### 4.4 Use Cases

- **Service discovery**: microservices register; clients discover via DNS/HTTP.
- **Health checking**: automatic failover when service unhealthy.
- **Configuration**: KV store for dynamic config.
- **Service mesh**: mTLS, intentions, observability.

## 5. Comparison

| Feature | ZooKeeper | etcd | Consul |
|---|---|---|---|
| Consensus | Paxos (Zab) | Raft | Raft |
| Data model | Hierarchical znodes | Flat KV | Hierarchical KV |
| Consistency | Linearizable writes | Linearizable | Strongly consistent KV |
| Sessions | Ephemeral nodes | Leases | Sessions |
| Watches | Yes | Yes | Yes (blocking queries) |
| Service discovery | Manual | Manual | Built-in |
| Health checks | No | No | Built-in |
| Primary use | Coordination | K8s state | Service mesh |

## 6. Failure Modes and Operations

### 6.1 ZooKeeper

- **Ensemble size**: odd number; tolerate (n-1)/2 failures.
- **Session timeout**: clients must heartbeat; session expiry deletes ephemeral nodes.
- **ZooKeeper Observer**: non-voting follower for read scaling.
- **JVM tuning**: heap size critical; GC pauses affect latency.

### 6.2 etcd

- **Cluster size**: 3 or 5 members; tolerate minority failures.
- **Compaction**: MVCC history grows; periodic compaction required.
- **Defragmentation**: reclaim space after deletes.
- **Backup**: `etcdctl snapshot save` for point-in-time backup.

### 6.3 Consul

- **Server vs client**: servers for state; clients for local caching and health.
- **Gossip**: eventual consistency for membership/health; KV is strongly consistent.
- **WAN latency**: cross-datacenter operations have higher latency.

## 7. When to Use What

- **ZooKeeper**: legacy systems, Hadoop ecosystem, systems needing hierarchical namespace and watches.
- **etcd**: Kubernetes-native, new systems needing simple KV with strong consistency.
- **Consul**: service mesh, service discovery, health checking, multi-datacenter.

Modern trend: etcd for Kubernetes-centric systems, Consul for service mesh, ZooKeeper for legacy/Hadoop.

## 8. Summary

Coordination services provide the shared state primitives—leader election, configuration, locks, watches—that distributed systems need. ZooKeeper pioneered the space with hierarchical znodes and watches; etcd simplified to flat KV with Raft; Consul added service discovery and health checking. Each makes different trade-offs (consistency vs availability, simplicity vs features). They're not for high-throughput data—they're for coordination metadata that enables larger systems to function correctly.

## 9. ZooKeeper Internals: Zab and the Znode Lifecycle

### 9.1 Zab: ZooKeeper Atomic Broadcast

ZooKeeper's replication protocol is Zab, a variant of Paxos optimized for the coordination workload. Unlike vanilla Paxos (which handles arbitrary proposals), Zab is designed for a **total order broadcast** of state updates: every write is assigned a globally ordered zxid (ZooKeeper transaction ID: epoch + counter), and all followers apply updates in zxid order.

Zab operates in three phases:

- **Discovery**: followers find the leader with the highest zxid.
- **Synchronization**: leader syncs followers to its state; any committed-but-not-applied transactions are replayed.
- **Broadcast**: steady-state; leader proposes writes, followers acknowledge, leader commits and broadcasts commit.

The key insight: Zab doesn't run full Paxos for every write. Once a stable leader is elected, writes use a simple two-phase broadcast (propose → ack → commit), much like Raft's AppendEntries. Leader changes trigger a synchronization phase to ensure no committed write is lost.

### 9.2 Znode Types and Session Semantics

ZooKeeper's data model is a tree of znodes, but the *types* encode coordination semantics:

- **Persistent**: exists until explicitly deleted. Used for configuration, naming.
- **Ephemeral**: tied to the client session; deleted when session expires. Used for leader election (leader's znode is ephemeral; failover is automatic), service registration, locks.
- **Sequential**: name gets a monotonically increasing 10-digit suffix (`/locks/lock-0000000001`). Combined with ephemeral, enables FIFO locks: lowest sequence number holds the lock; watch predecessor for release.

**Sessions** are the unit of failure detection: clients maintain heartbeat; if no heartbeat within `sessionTimeout` (default 2× tickTime, typically 40s), the session expires and all ephemeral znodes are deleted. This is how ZooKeeper detects dead clients without explicit failure detectors.

**Watches** are one-shot triggers: `exists(path, watch=true)` registers a watch; when the znode changes (created, deleted, data changed), the client gets a notification. Watches are not persistent—you re-register after each notification. This enables efficient "notify me when config changes" without polling.

### 9.3 Consistency Guarantees

ZooKeeper provides **linearizable writes** and **sequential consistency** for reads by default. For linearizable reads, use `sync()` before `getData()` or set `sync` on the read. The guarantees:

- **Atomicity**: each operation is atomic.
- **Consistency**: all clients see the same order of updates (with sync).
- **Isolation**: operations appear sequential.
- **Durability**: committed writes survive leader changes.

ZooKeeper does *not* provide isolation between concurrent operations—two clients can interleave operations; use `multi()` for atomic batches or implement locking on top.

### 9.4 Curator: The Missing Client Library

Raw ZooKeeper API is notoriously tricky (connection management, retries, ephemeral node handling). **Apache Curator** provides high-level recipes:

- `LeaderLatch`/`LeaderSelector`: leader election.
- `InterProcessMutex`/`ReadWriteLock`: distributed locks.
- `NodeCache`/`PathChildrenCache`: watches with caching.
- `ServiceDiscovery`: service registration.

Almost all production ZooKeeper usage goes through Curator; raw API is for building Curator-like abstractions.

## 10. etcd Internals: Raft, MVCC, and Leases

### 10.1 Raft in etcd

etcd uses Raft (see treatise 05) for consensus. Cluster members are called **members**; one is leader, others followers. All writes go through leader; reads can be served by followers (with `--linearizable` flag for strong reads).

Key etcd-specific details:

- **Cluster size**: 3 or 5 members recommended; tolerate minority failures.
- **Learner members**: non-voting members for read scaling or staging.
- **Pre-vote**: prevents disruptive elections when leader is healthy but partitioned.

### 10.2 MVCC Storage

etcd stores every key with a **mod_revision** (monotonic counter incremented on each write). Old versions are retained for a configurable history window (`--max-txn-ops`, compaction). This enables:

- **Point-in-time reads**: `get(key, rev=X)` returns value at revision $X$.
- **Watch with revision**: `watch(key, start_revision=X)` gets changes since $X$.
- **Transactions with revision checks**: `txn(compare(key, mod_revision, =, X), ...)` for optimistic concurrency.

MVCC history grows unboundedly without compaction; `compact(rev)` discards old versions. Operators must schedule periodic compaction and defragmentation.

### 10.3 Leases and Sessions

etcd's **lease** mechanism is like ZooKeeper's ephemeral nodes but more explicit:

- Client grants a lease with TTL (e.g., 10s); keys can be attached to lease.
- Client must `keepalive` the lease before TTL; if it fails, lease expires and all attached keys are deleted.
- Used for leader election: leader creates key `/leader` with lease; lowest lease ID is leader; followers watch for key deletion.

### 10.4 etcd in Kubernetes

etcd is Kubernetes' backing store: all cluster state (pods, services, configmaps, secrets, custom resources) lives in etcd. The API server reads/writes etcd; controllers watch for changes. This makes etcd performance critical: a slow etcd stalls the entire cluster. Best practices: dedicated nodes, SSD storage, 3 or 5 members, monitoring `etcd_server_slow_apply` and disk fsync latency.

## 11. Consul Internals: Gossip, Health, and the Catalog

### 11.1 Architecture

Consul has two agent types:

- **Server agents**: participate in Raft consensus; store KV and service catalog; typically 3 or 5 per datacenter.
- **Client agents**: run on every node; forward requests to servers; cache responses; perform local health checks; join the gossip pool.

**Gossip protocol** (SWIM-based): agents periodically exchange membership, health status, and KV updates via epidemic dissemination. Eventually consistent for membership/health; KV writes are strongly consistent via Raft.

### 11.2 Service Discovery

Services register with Consul via HTTP API or service definition file:

```hcl
service {
  name = "web"
  port = 8080
  check {
    http = "http://localhost:8080/health"
    interval = "10s"
    timeout = "1s"
  }
}
```

Clients discover via DNS (`web.service.consul`) or HTTP API (`/v1/catalog/service/web`). Health checks automatically mark instances unhealthy; DNS returns only healthy instances (unless `?passing=false`).

### 11.3 KV Store and Sessions

Consul's KV is hierarchical (`foo/bar/baz`) with sessions for locks:

- **Session**: time-bound; must be renewed; invalidation releases held locks.
- **Lock acquisition**: `PUT /v1/kv/lock?acquire=session-id` returns `true`/`false`.
- **Lock delay**: after release, lock held for delay period to prevent immediate re-acquisition during failover.

### 11.4 Connect: Service Mesh

Consul Connect provides mTLS service-to-service encryption, intentions (service A can call service B), and observability—without application changes via sidecar proxies (Envoy). This is Consul's differentiator vs ZooKeeper/etcd.

## 12. Choosing and Operating

### 12.1 Decision Framework

| Need | ZooKeeper | etcd | Consul |
|---|---|---|---|
| Leader election | Yes (ephemeral sequential) | Yes (leases) | Yes (sessions) |
| Config storage | Yes (znodes) | Yes (KV) | Yes (KV) |
| Service discovery | Manual (use Curator) | Manual | Built-in |
| Health checking | No | No | Built-in |
| Service mesh | No | No | Connect |
| Kubernetes native | No (legacy) | Yes (etcd is K8s store) | Optional |
| Multi-datacenter | Manual | Manual | Built-in federation |
| Operational complexity | High (JVM, ensemble) | Medium | Medium |

### 12.2 Operational Pitfalls

**ZooKeeper**: JVM GC pauses cause session timeouts; ensemble must be odd-sized; snapshot/log cleanup needed; observers for read scaling.

**etcd**: compaction required to bound MVCC history; defragmentation after mass deletes; backup via `etcdctl snapshot save`; monitor fsync latency on disk.

**Consul**: server vs client agent balance; gossip can overwhelm large clusters (use network segments); WAN federation adds latency; ACL tokens must be managed.

### 12.3 Modern Alternatives

- **Kubernetes itself**: for K8s-native coordination, use Leases, ConfigMaps, or custom resources instead of external ZooKeeper/etcd.
- **HashiCorp Serf**: lightweight gossip for membership only (no KV/consensus).
- **etcd-operator / Vitess topo**: domain-specific coordination on top of etcd/ZooKeeper.
- **FoundationDB**: for workloads needing both coordination and high-throughput KV.

## 13. Exercises

1. **Leader election implementation.** Implement leader election using ZooKeeper ephemeral sequential znodes: describe the algorithm step-by-step, including watch setup, session expiry handling, and the race when a leader dies and a follower takes over.

2. **etcd transaction.** Write an etcd `txn` that implements compare-and-swap: read current value, modify if it matches expected revision, return success/failure. Show the `etcdctl` or client API calls.

3. **Consul health check.** Design a Consul health check for a service that depends on a database: what check type, what interval/timeout, and how does Consul handle the check failing vs the service being slow?

4. **ZooKeeper vs etcd migration.** Your team uses ZooKeeper for leader election and config. You're migrating to Kubernetes. What changes: can you use Kubernetes Leases instead? What features do you lose?

5. **Consistency analysis.** ZooKeeper provides sequential consistency for reads by default. Is a follower read guaranteed to see the latest write? What must the client do for linearizable reads? How does this compare to etcd's default read consistency?

## 14. Further Reading

- Hunt et al., "ZooKeeper: Wait-free Coordination for Internet-scale Systems" (USENIX ATC 2010) — the original paper.
- ZooKeeper documentation and Curator recipes — API and patterns.
- etcd documentation and the Raft paper — consensus and MVCC.
- HashiCorp Consul documentation — service discovery, health, Connect.
- Kleppmann, *Designing Data-Intensive Applications*, Ch. 5 — coordination services comparison.

## 15. Worked Example: Leader Election with etcd

**Scenario**: 3-node cluster needs to elect a leader for a singleton task (e.g., cron job runner).

**Algorithm**:
1. Each node attempts to create key `/leader` with a lease (TTL 10s) and keepalive.
2. etcd assigns `create_revision` to each key; lowest revision wins.
3. Winner becomes leader; others watch `/leader` for deletion.
4. Leader performs keepalive every 5s; if it crashes, lease expires after 10s, key deleted.
5. Watchers get notification; new election: next node creates key, lowest revision wins.

**Implementation sketch** (etcd client):

```go
// Campaign for leadership
resp, _ := client.Txn(ctx).Then(
    clientv3.OpPut("/leader", nodeID, clientv3.WithLease(leaseID)),
).Commit()

// Check if we're leader
getResp, _ := client.Get(ctx, "/leader")
if string(getResp.Kvs[0].Value) == nodeID {
    // We are leader
}

// Watch for leader changes
wch := client.Watch(ctx, "/leader")
for wr := range wch {
    // Leader changed; re-campaign
}
```

**Failure handling**: if leader's keepalive fails (network partition), lease expires; new leader elected. Old leader, upon reconnect, sees it's no longer leader and steps down.

## 16. Coordination Service Anti-Patterns

- **Using ZooKeeper as a database**: storing large data; ZooKeeper is for coordination metadata, not data storage. Fix: use real database; ZooKeeper for config/locks only.
- **Ignoring session timeouts**: ephemeral nodes deleted on session expiry; if timeout too short, false failovers; too long, slow failover. Fix: tune based on network conditions; use Curator's `sessionTimeout`.
- **Polling instead of watches**: repeatedly `getData` instead of `exists(watch=true)`; wasteful. Fix: use watches for change notification.
- **Tight coupling to one service**: all coordination through ZooKeeper; if it fails, system stops. Fix: design for graceful degradation; cache critical config locally.
- **No backup/restore**: ZooKeeper data loss = lost ephemeral nodes, locks, leader state. Fix: regular snapshots (`zkSnapshot`), backup to external storage.
- **Overusing sequential nodes**: creating many sequential znodes for queues; performance degrades. Fix: use proper message queues for high-throughput; ZooKeeper for coordination only.
- **Ignoring ensemble size**: even-sized ensembles can split-brain. Fix: always odd (3, 5, 7); tolerate (n-1)/2 failures.
