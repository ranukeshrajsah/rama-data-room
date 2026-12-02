---
id: ds-11-locking-distributed
title: "Distributed Locking and Scheduling"
domain: distributed-systems
subdomain: coordination
description: "Mutual exclusion and scheduling in distributed systems: distributed locks (Zookeeper, etcd, Redis), lock granularity, deadlock detection and prevention, fair scheduling, priority scheduling, and the challenges of coordinating concurrent access across network boundaries."
abstract: "This treatise examines mutual exclusion and scheduling in distributed systems. It covers distributed lock implementations: ZooKeeper ephemeral sequential nodes, etcd leases, Redis Redlock, and database advisory locks. It discusses lock granularity (coarse vs fine), lock ordering to prevent deadlock, deadlock detection (wait-for graphs) and prevention (timeouts, wound-wait), fair scheduling (FIFO queues), priority scheduling, and the challenges of clock skew and network partitions. It provides practical guidance for implementing distributed locks correctly and avoiding common pitfalls."
keywords: [distributed lock, mutual exclusion, deadlock, scheduling, ZooKeeper, etcd, Redlock, fair scheduling]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kleppmann — 'How to do distributed locking', blog post 2016"
  - "Redlock algorithm specification; Redis documentation"
  - "Coffman et al. — 'System Deadlocks', ACM Computing Surveys 1971"
evidence_class: widely_accepted_practice
related: [ds-04-coordination, ds-05-consensus, ds-12-fault-tolerance]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/11_locking_scheduling.md
document_type: document
last_reviewed: 2026-11-25
---

# Distributed Locking and Scheduling

## 1. The Need for Distributed Locks

In single-threaded systems, locks protect shared resources. In distributed systems, multiple processes on different machines need mutual exclusion: only one should access a resource at a time.

Use cases:
- **Leader election**: only one leader coordinates.
- **Critical sections**: protect shared resources (files, databases, external APIs).
- **Job scheduling**: ensure only one instance runs a scheduled task.
- **Rate limiting**: coordinate request quotas across instances.

## 2. Distributed Lock Implementations

### 2.1 ZooKeeper Locks

Create ephemeral sequential znode; lowest sequence number holds lock; watch predecessor for release.

```python
# Acquire lock
def acquire_lock(zk, lock_path):
    # Create sequential ephemeral znode
    lock_znode = zk.create(f"{lock_path}/lock-", ephemeral=True, sequential=True)
    while True:
        children = zk.get_children(lock_path)
        if lock_znode == min(children):
            return lock_znode  # We have the lock
        # Watch predecessor
        predecessor = get_predecessor(children, lock_znode)
        zk.exists(f"{lock_path}/{predecessor}", watch=True)
        time.sleep(0.1)  # Wait for watch event

# Release lock
def release_lock(zk, lock_path, lock_znode):
    zk.delete(f"{lock_path}/{lock_znode}")
```

**Advantages**: automatic release on session end; FIFO ordering; fault-tolerant (ZooKeeper ensemble).
**Disadvantages**: requires ZooKeeper; lock acquisition latency ~ms.

### 2.2 etcd Locks

Create key with lease; lowest key holds lock; watch predecessor.

```go
// Acquire lock
func acquireLock(client *clientv3.Client, lockPath string) (string, error) {
    // Create lease
    lease, err := client.Grant(context.Background(), 10) // 10s TTL
    // Create key with lease
    key := fmt.Sprintf("%s/lock-%d", lockPath, time.Now().UnixNano())
    _, err = client.Put(context.Background(), key, "", clientv3.WithLease(lease.ID))
    // Check if we have lowest key
    for {
        resp, _ := client.Get(context.Background(), lockPath, clientv3.WithPrefix(), clientv3.WithSort(clientv3.SortByKey, clientv3.SortAscend))
        if resp.Kvs[0].Key == []byte(key) {
            return key, nil // We have the lock
        }
        // Watch predecessor
        // ... wait for change
    }
}
```

**Advantages**: simple KV interface; leases auto-expire; Raft consistency.
**Disadvantages**: etcd cluster required; lock latency ~ms.

### 2.3 Redis Redlock

Acquire lock on majority of Redis instances (e.g., 3 of 5); release on all.

```python
import redis

def acquire_lock(redis_clients, lock_name, ttl=10):
    identifier = str(uuid.uuid4())
    votes = 0
    for client in redis_clients:
        if client.set(lock_name, identifier, nx=True, px=ttl*1000):
            votes += 1
    return votes > len(redis_clients) / 2  # Majority

def release_lock(redis_clients, lock_name, identifier):
    for client in redis_clients:
        if client.get(lock_name) == identifier:
            client.delete(lock_name)
```

**Advantages**: no central coordinator; works with existing Redis.
**Disadvantages**: complex; clock assumptions; safety debated (Kleppmann vs Antirez); requires majority of independent instances.

### 2.4 Database Advisory Locks

PostgreSQL `pg_advisory_lock`, MySQL `GET_LOCK`.

```sql
-- PostgreSQL
SELECT pg_advisory_lock(12345);  -- acquire
-- ... critical section ...
SELECT pg_advisory_unlock(12345);  -- release
```

**Advantages**: simple; uses existing DB; session-scoped.
**Disadvantages**: tied to DB connection; not fault-tolerant if DB fails.

## 3. Lock Properties

### 3.1 Mutual Exclusion

Only one holder at a time. Must be guaranteed even during failures.

### 3.2 Deadlock Freedom

No circular wait. Prevented by lock ordering, timeouts, or deadlock detection.

### 3.3 Fairness

Locks granted in FIFO order; no starvation. ZooKeeper/etcd sequential nodes provide FIFO.

### 3.4 Fault Tolerance

Lock survives node failures; auto-released on session end (ephemeral/lease).

## 4. Deadlock Prevention and Detection

### 4.1 Deadlock Conditions (Coffman)

Deadlock requires all four:
1. **Mutual exclusion**: resource held exclusively.
2. **Hold and wait**: hold one resource, wait for another.
3. **No preemption**: resources can't be taken.
4. **Circular wait**: circular chain of waits.

Break any one to prevent deadlock.

### 4.2 Prevention Strategies

- **Lock ordering**: always acquire locks in global order (e.g., by resource ID).
- **Timeout**: acquire with timeout; release all on timeout.
- **Wound-wait**: older transaction wounds (aborts) younger; younger waits.
- **Wait-die**: older waits; younger dies (aborts).
- **Try-lock**: non-blocking acquire; retry later.

### 4.3 Detection

- **Wait-for graph**: nodes = transactions, edges = waits; cycle = deadlock.
- **Timeout**: if lock not acquired in time, assume deadlock and abort.

## 5. Lock Granularity

- **Coarse-grained**: one lock for entire resource (e.g., table lock). Simple but low concurrency.
- **Fine-grained**: locks per row/record. High concurrency but overhead.
- **Hierarchical**: intention locks (IS, IX) on parent, X/S on child—used in databases.

Trade-off: finer granularity = more concurrency but more locks to manage.

## 6. Scheduling in Distributed Systems

### 6.1 Fair Scheduling

FIFO queues ensure no starvation. ZooKeeper/etcd sequential nodes provide FIFO lock acquisition.

### 6.2 Priority Scheduling

Higher-priority tasks preempt lower-priority. Challenges: priority inversion (low-priority holds lock needed by high-priority), starvation of low-priority.

Mitigations:
- **Priority inheritance**: low-priority lock holder temporarily gets high priority.
- **Priority ceiling**: lock's priority = max priority of potential holders.

### 6.3 Real-Time Scheduling

For hard real-time systems: rate-monotonic, earliest-deadline-first. Distributed real-time is research area.

## 7. Common Pitfalls

### 7.1 Lock Leaks

Failure to release lock on exception/crash. Mitigations: try-finally, auto-expiry (TTL/lease), session-based locks.

### 7.2 Clock Skew

TTL/lease based on wall-clock time; skew can cause premature expiry or extended holding. Use monotonic clocks where possible; accept skew for distributed locks.

### 7.3 Network Partitions

During partition, lock holder may be isolated; others may acquire lock → split-brain. Mitigations: fencing tokens, consensus-based locks (ZooKeeper/etcd), Redlock majority.

### 7.4 Lock Convoying

High contention on single lock serializes access. Mitigations: finer granularity, sharding, lock-free data structures.

## 8. Practical Guidance

- **Use existing solutions**: ZooKeeper/etcd for most cases; Redlock only if Redis already deployed and safety requirements understood.
- **Set TTLs**: prevent indefinite lock holding; auto-release on failure.
- **Use fencing tokens**: monotonic tokens prevent stale holders from acting (e.g., ZooKeeper zxid, etcd revision).
- **Monitor lock contention**: metrics on acquisition time, wait time, hold time.
- **Test failure scenarios**: kill lock holder, partition network, verify recovery.

## 9. Summary

Distributed locking provides mutual exclusion across machines but is fraught with challenges: failure handling, deadlock prevention, clock skew, and network partitions. ZooKeeper and etcd provide robust lock primitives via ephemeral nodes and leases; Redlock offers Redis-based locking with debated safety; database advisory locks are simple but limited. The key principles: use TTLs, implement fencing tokens, test failure scenarios, and prefer existing solutions over custom implementations.

## 10. Formal Properties of a Correct Distributed Lock

Let us state what "correct" means precisely, because several popular implementations satisfy only subsets of these properties.

**Definition (mutex service).** A lock service manages a set of named locks. Its operations are `acquire(lock, client) → token` and `release(lock, token)`. A correct implementation must satisfy:

1. **Mutual exclusion (safety):** at any time, at most one client holds a given lock.
2. **Deadlock freedom:** no set of clients waits forever in a circular dependency.
3. **Starvation freedom (liveness, weak):** a client that continuously requests a lock and does not crash eventually acquires it—*provided the service itself remains available*.
4. **Fault tolerance:** if a holder crashes or its session/lease expires, the lock is eventually released without operator intervention.
5. **Fairness (optional):** acquisition order approximates request order.

**Theorem (the fencing requirement).** Mutual exclusion of the *lock service* does not imply mutual exclusion of *the protected resource*. If a holder $H$ is paused (GC pause, network partition, VM suspend) past its lease expiry, the service may grant the lock to $H'$; when $H$ resumes it still believes it holds the lock. Both can now act on the resource. The only general fix is a **fencing token**: every acquire returns a monotonically increasing token $t$; the protected resource rejects any operation bearing a token smaller than the highest it has seen. Then a stale $H$ with token $t$ is harmless once $H'$ holds $t' > t$.

*Proof sketch of necessity.* Suppose no fencing exists and the resource accepts operations without checking holder identity. Construct the pause scenario: $H$ acquires at $t_0$, is partitioned, lease expires at $t_1$, $H'$ acquires at $t_2$. $H$'s in-flight operation issued at $t_3 > t_2$ cannot be distinguished from $H'$'s. Since the network cannot order $H$'s delayed message relative to $t_2$ (asynchrony), no correct resource-side check can reject it—unless the message carries evidence of its epoch (the fencing token). $\square$

This theorem is why ZooKeeper/etcd locks are *almost* sufficient: their zxid/ModRevision provides a natural fencing token, and serious deployments pass it to the resource (e.g., a storage layer that rejects writes with stale revisions).

## 11. Redlock Analysis: The Contested Case

Redlock acquires the lock on a majority of $N$ independent Redis instances and requires the lock's TTL to exceed the acquisition time by a safety margin. The debate (Kleppmann 2016 vs. Antirez's rebuttal) reduces to a modeling question:

- **Kleppmann's objection:** correctness relies on *bounded clock drift* across instances and on the assumption that pause durations are bounded. If a GC pause exceeds the TTL on the client holding the lock, the client may believe it holds the lock while others have acquired it. Moreover, Redis persistence/failover can resurrect a lock key after it was deleted (if replicas lag), breaking mutual exclusion entirely.
- **Antirez's defense:** with proper TTL margins and no-failover configurations, the probability of violation is low enough for many use cases; and fencing tokens eliminate the residual risk.

**Engineering verdict.** Redlock is acceptable for *advisory* locking where a rare mutual-exclusion violation is tolerable (deduplication, best-effort job scheduling). It is unacceptable as the sole guard for correctness-critical sections (account debits, unique constraint enforcement) unless paired with fencing tokens or unless you can bound pauses and disable failover data-loss windows. ZooKeeper/etcd remain the safer default because their lock release is tied to session liveness detected by the *service*, not to a client-held TTL.

## 12. Lock Granularity: A Quantitative View

Coarse vs. fine granularity is a concurrency-vs-overhead trade-off that can be modeled:

- Let $k$ be the number of independent lockable units. A workload needing any two units simultaneously requires $\binom{k}{2}$ pairwise orderings under a global lock order; deadlock-free hierarchical locking is manageable for small $k$, painful for large $k$.
- Throughput ceiling under a single coarse lock: $1 / (\text{critical section latency} + \text{lock overhead})$. If the critical section is 10 ms of work and lock acquisition adds 2 ms, one lock caps the resource at ~83 ops/sec regardless of how many cores the work could use.
- Finer granularity multiplies the ceiling but adds per-acquisition RTTs and memory (each lock is a znode/lease/key). Rule of thumb: shard the lock *along the same dimension you shard the data*—a lock per tenant, per shard, or per aggregate—so lock scope matches data scope and cross-lock transactions stay rare.

**Intention locks** (the IS/IX/S/X scheme from databases) deserve mention here because they solve exactly this at scale: a transaction takes an intention lock on a parent (table) and a full lock on the child (row), giving conflict detection at coarse granularity with row-level concurrency. Distributed analogues appear in Spanner/CockroachDB as lock-table entries per key range.

## 13. Worked Example: Leader Election vs. Mutex

A common confusion: a distributed *mutex* (at most one holder) is not the same as *leader election* (exactly one stable leader with failover). A mutex grants the lock to whoever asks first and releases on completion; a leader holds indefinitely until failure. Implementations differ:

- **etcd election:** `concurrency.NewElection(client, "/election").Campaign(ctx)`—the session with the lowest lease revision wins; others watch the predecessor. On session expiry the lock auto-releases and the next candidate is promoted. This gives *eventual* leadership with a brief gap—fine for most coordination, unacceptable if a hard real-time failover bound is required (which no asynchronous system can provide anyway, per FLP).
- **ZooKeeper leader latch:** ephemeral `/leader` znode; followers `exists(/leader, watch=True)`; on NodeDeleted, race to `create`—first creator wins (ZooKeeper's atomic create gives total order).

Both share the same substrate as mutex locks; the difference is hold duration and the requirement that exactly-one-leader be *stable* (no flapping). Anti-flapping techniques: hysteresis (require $k$ consecutive missed heartbeats before re-election), pre-vote (a candidate must collect votes without actually disrupting the leader first), and lease durations long enough to cover GC pauses.

## 14. Pseudocode: A Correct Lock Client

```python
class FencedLock:
    def __init__(self, client, lock_path, ttl_ms=10000):
        self.client = client          # etcd/ZooKeeper client
        self.path = lock_path
        self.ttl_ms = ttl_ms
        self.token = None             # fencing token from service
        self.lease = None

    def acquire(self, timeout_s=5.0):
        deadline = time.monotonic() + timeout_s
        while time.monotonic() < deadline:
            self.lease = self.client.grant(self.ttl_ms // 1000)
            # create key = lock_path + "/" + str(time.time_ns())
            self.key = self.client.put(self.path + "/" + str(time.time_ns()),
                                       lease=self.lease)
            if self.is_lowest():
                self.token = self.client.get_revision(self.key)  # fencing token
                self._keepalive()   # renew lease until release
                return True
            self.client.revoke(self.lease)  # not lowest; release and retry
            self._wait_for_change()
        return False

    def release(self):
        if self.lease:
            self.client.revoke(self.lease)   # deletes key; wakes successor
            self.lease = None
        # resource side: reject ops with token < max_seen_token
```

Key correctness details: (a) lease TTL comfortably exceeds worst-case pause (GC, scheduling); (b) the keepalive loop renews *before* expiry; (c) release revokes the lease rather than deleting the key directly, so a crashed client can't strand the lock; (d) the fencing token is captured at grant time and passed to every protected operation.

## 15. Scheduling: Beyond Mutual Exclusion

Once mutual exclusion works, scheduling determines *who goes next*.

- **FIFO via sequential znodes/leases** (ZooKeeper, etcd): natural, fair, starvation-free *if* waiters queue. Implementations that poll-and-retry destroy FIFO unless they re-check queue position atomically.
- **Priority queues:** dangerous in distributed settings—priorities invite inversion (a low-priority holder blocks a high-priority waiter). Priority inheritance requires the lock service to know the waiters' priorities and boost the holder's effective priority; few production lock services implement this.
- **Work stealing / work sharing:** for *task* scheduling (not locks), idle workers pull tasks from busy queues. Centralized schedulers (Kubernetes, Mesos) use optimistic concurrency: offer a task, get an acceptance epoch, proceed only if epoch unchanged—a fencing pattern again.
- **Rate limiting as scheduling:** distributed rate limiters are locks over a counter. Fixed-window counters are simple but bursty at boundaries; sliding-window logs are accurate but memory-heavy; token buckets with gossip-synced state approximate well. The same quorum/lease trade-offs apply: a strictly correct distributed rate limiter needs coordination; approximate limiters (local buckets with periodic sync) accept bounded over-admission.

## 16. Exercises

1. **Fencing scenario.** Walk through the pause-and-resume scenario for an etcd lock protecting a bank transfer. Show the exact interleaving where mutual exclusion fails *without* fencing and prove the fencing token prevents it.
2. **Deadlock construction.** Two clients each acquire lock A then lock B under opposite orders. Draw the wait-for graph and show the cycle; then show that imposing a global lock order (by resource name hash) makes the cycle impossible.
3. **Redlock evaluation.** List the three assumptions Redlock's safety proof requires. For each, describe a realistic violation and whether fencing tokens mitigate it.
4. **Fairness analysis.** A lock service grants to the lowest znode sequence but clients poll every 100 ms with jitter. Construct an execution where a later requester acquires before an earlier one, and explain what property is actually violated (FIFO vs. starvation-freedom).
5. **Design problem.** Design a distributed scheduler ensuring exactly one instance of a cron job runs per minute across 50 replicas, tolerating partitions. Specify the lock type, TTL, fencing needs, and what happens during a partition where two sides both think they hold the lock.

## 17. Operating Locks at Scale

Lock services are small but critical-path infrastructure; their failure modes are subtle:

- **Lock convoy metrics.** Track acquisition latency (time from request to grant), hold time (grant to release), and queue depth per lock name. A rising acquisition latency with flat hold time signals contention growth; a rising hold time signals a slow critical section or a leaked lock being held until TTL expiry.
- **Lease renewal failures.** If keepalives start failing, either the client is overloaded or the lock service is degraded. Alert on renewal error rate *before* locks start expiring en masse—mass expiry causes thundering-herd re-acquisition.
- **Hot lock names.** A single lock name (e.g., `global-config`) serializing an entire fleet is the distributed equivalent of a global interpreter lock. Instrument per-name hold counts and split hot locks along data boundaries.
- **Failure drills.** Periodically kill the lock holder mid-critical-section and the lock service node during an election; verify that (a) the lock is released via session/lease expiry, (b) waiters acquire in order, and (c) fenced operations from the dead holder are rejected by the resource.
- **Clock discipline.** TTLs and leases depend on time; run NTP discipline checks on lock clients, and prefer monotonic clocks for client-side timeouts. Server-side lease expiry should rely on the service's own clock to minimize cross-machine skew.

## 18. Further Reading

- Kleppmann, "How to do distributed locking" (2016) and Antirez's "Is Redlock safe?"—the canonical fencing-token debate.
- Burrows, "The Chubby Lock Service" (OSDI 2006)—the original lock-service paper; lease + sequencer numbers.
- Hunt et al., "ZooKeeper: Wait-free coordination for Internet-scale systems" (ATC 2010).
- Gray & Cheriton, "Leases: an efficient fault-tolerant mechanism for distributed file cache consistency" (SOSP 1989)—the original lease abstraction.
- Ongaro & Ousterhout, "In Search of an Understandable Consensus Algorithm" (USENIX ATC 2014)—Raft, the substrate under etcd locks.
- Coffman, Elphick & Shoshani, "System Deadlocks" (ACM Computing Surveys 1971)—the four Coffman conditions.
- Birman, "The Process Pair: Consolidating Byzantine Generals and Transactions for Failure-Prone Distributed Systems"—context on why lock services ultimately rest on consensus.
- Distributed Systems course notes (MIT 6.824 / Stanford CS244B) for worked Raft-lock and lease implementations.
- Weihl, "Distributed Programming in Linda"—an alternative coordination paradigm worth comparing against lock-based designs.
