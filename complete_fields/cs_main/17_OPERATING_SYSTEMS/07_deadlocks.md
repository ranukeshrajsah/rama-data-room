---
id: os-007
title: Deadlocks
domain: operating_systems
subdomain: deadlock
abstract: The conditions that cause deadlock, detection and prevention strategies, deadlock avoidance algorithms, and recovery mechanisms — including practical examples and the role of lock ordering and resource management.
keywords: [deadlock, circular wait, hold and wait, mutual exclusion, no preemption, deadlock detection, deadlock prevention, deadlock avoidance, resource allocation graph]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Coffman et al., System Deadlocks", "Linux kernel documentation, deadlock"]
evidence_class: widely_accepted_practice
related: ["os-006", "os-008", "os-016"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/07_deadlocks.md
document_type: document
last_reviewed: 2026-11-25
---

# Deadlocks



## 1. Introduction

A deadlock is a situation where two or more processes/threads are blocked forever, each waiting for a resource held by another. No thread can proceed, and the system hangs. Deadlocks are a fundamental problem in concurrent systems: they can occur whenever processes compete for resources, and they can be difficult to detect and resolve.

This treatise covers the conditions that cause deadlock, detection and prevention strategies, deadlock avoidance algorithms, and recovery mechanisms. It builds on the synchronization primitives treatise and sets the stage for the IPC treatise.

## 2. Deadlock Conditions

For a deadlock to occur, four conditions must hold simultaneously (Coffman's conditions):

### 2.1 Mutual exclusion

Resources are non-shareable: only one process can use a resource at a time. If resources were shareable, deadlock couldn't occur.

### 2.2 Hold and wait

A process holds at least one resource and waits for another resource held by a different process.

### 2.3 No preemption

Resources cannot be forcibly taken from a process; they must be released voluntarily.

### 2.4 Circular wait

A set of processes are waiting for each other in a circular chain: process A waits for B, B waits for C, C waits for A.

If any of these conditions is broken, deadlock cannot occur.

## 3. Deadlock Examples

### 3.1 Classic deadlock

Two threads each hold a mutex and try to acquire the other's mutex:

```c
// Thread 1
lock(mutex1);
lock(mutex2);  // Blocks: Thread 2 holds mutex2
unlock(mutex2);
unlock(mutex1);

// Thread 2
lock(mutex2);
lock(mutex1);  // Blocks: Thread 1 holds mutex1
unlock(mutex1);
unlock(mutex2);
```

Both threads hold one mutex and wait for the other → deadlock.

### 3.2 Dining philosophers

Five philosophers sit at a round table, each with a fork between them. Each philosopher alternates between thinking and eating. To eat, a philosopher needs both forks. If all philosophers pick up their left fork simultaneously, each waits for the right fork held by the neighbor → deadlock.

### 3.3 Database deadlock

Two transactions each lock a row and try to lock the other's row:

```sql
-- Transaction 1
UPDATE table SET x=1 WHERE id=1;  -- Locks row 1
UPDATE table SET x=2 WHERE id=2;  -- Blocks: Transaction 2 holds row 2

-- Transaction 2
UPDATE table SET x=3 WHERE id=2;  -- Locks row 2
UPDATE table SET x=4 WHERE id=1;  -- Blocks: Transaction 1 holds row 1
```

Both transactions hold one row and wait for the other → deadlock.

## 4. Deadlock Detection

### 4.1 Resource allocation graph

A resource allocation graph represents processes (circles) and resources (squares). Edges show allocation (process → resource) and request (resource → process). A cycle in the graph indicates deadlock (for single-instance resources).

For multi-instance resources, a cycle doesn't necessarily mean deadlock — need to check if there's a cycle of processes each waiting for resources held by the next.

### 4.2 Wait-for graph

A wait-for graph shows which processes are waiting for which other processes. A cycle in the wait-for graph indicates deadlock. This is simpler than resource allocation graphs and works for multiple resource types.

### 4.3 Detection algorithm

Deadlock detection can be done by:

- **Periodic detection**: run detection algorithm periodically (e.g., every second). Simple but may miss deadlocks between checks.
- **On-demand detection**: run detection when a process requests a resource. More accurate but more overhead.
- **Timeout detection**: if a process waits too long, assume deadlock and take action.

## 5. Deadlock Prevention

### 5.1 Break Coffman's conditions

**Mutual exclusion**: make resources shareable (e.g., read-only files can be shared). Not always possible.

**Hold and wait**: require processes to request all resources at once before execution. Prevents hold-and-wait but is impractical (processes may not know all resources in advance).

**No preemption**: allow the OS to forcibly take resources from processes. Complex to implement and can cause data corruption.

**Circular wait**: impose a total ordering on resources; processes must request resources in order. Simple and effective but can reduce concurrency.

### 5.2 Lock ordering

The most practical deadlock prevention is **lock ordering**: impose a global order on locks; processes must acquire locks in that order. This prevents circular wait. For example, if there are two mutexes A and B, always acquire A before B.

**Hierarchical locking**: locks are organized in a hierarchy; processes can only acquire locks at the same or lower levels. This prevents circular wait but can be complex.

## 6. Deadlock Avoidance

### 6.1 Banker's algorithm

The Banker's algorithm (Dijkstra) avoids deadlock by ensuring that resource allocation never leads to an unsafe state. It requires knowing each process's maximum resource needs and current allocations. The algorithm grants a request only if the resulting state is safe (there's a sequence of allocations that allows all processes to complete).

**Advantages**: safe, no deadlocks.
**Disadvantages**: requires knowing future resource needs (impossible in practice), reduces concurrency.

### 6.2 Resource reservation

Reserve resources in advance before execution. This prevents hold-and-wait but requires knowing resource needs in advance.

## 7. Deadlock Recovery

### 7.1 Process termination

Terminate one or more processes involved in the deadlock. Simple but loses work.

### 7.2 Resource preemption

Forcefully take resources from processes and give them to others. Complex and can cause data corruption.

### 7.3 Rollback

Checkpoint processes periodically; on deadlock, rollback to last checkpoint and retry with different resource allocation. Used in database systems.

## 8. Practical Deadlock Avoidance

### 8.1 Lock ordering

The most practical approach: impose a global order on locks; acquire them in order. This prevents circular wait without reducing concurrency.

### 8.2 Lock timeouts

Use lock timeouts: if a lock can't be acquired within a timeout, fail and retry with backoff. This prevents indefinite blocking but doesn't prevent deadlock (just detects it).

### 8.3 Try-lock

Use `trylock()` instead of `lock()`: if the lock can't be acquired immediately, fail and try a different approach. This can prevent deadlock but requires careful design.

### 8.4 Deadlock detection

For systems where deadlock can't be prevented, implement deadlock detection and recovery. Detection algorithms can run periodically or on-demand.

## 9. Deadlock in Modern Systems

### 9.1 Database deadlocks

Databases use deadlock detection and resolution: when a deadlock is detected, one transaction is chosen as the victim and rolled back. This is standard practice in database systems.

### 9.2 Kernel deadlocks

Kernel deadlocks are rare but can occur (e.g., lock ordering bugs, interrupt handlers). Linux has lockdep (lock dependency checker) to detect potential deadlocks at runtime.

### 9.3 Distributed deadlocks

Distributed systems can have deadlocks across nodes. Detection requires global knowledge, which is expensive. Practical systems use timeouts, retries, and careful design to avoid deadlocks.

## 10. Conclusion

Deadlocks are a fundamental problem in concurrent systems. Understanding the conditions that cause deadlock, detection and prevention strategies, and recovery mechanisms is essential for concurrent programming. The most practical approach is lock ordering: impose a global order on locks to prevent circular wait. The treatises that follow examine IPC and other aspects of concurrency in detail.

## 11. Why Four Conditions: A Proof Sketch

Coffman's conditions are not merely a checklist — they are *necessary and jointly sufficient*. The necessity direction is straightforward: each condition removes a way a circular wait could form. Mutual exclusion means a resource can't be shared to break the cycle; hold-and-wait means a process can't acquire everything it needs atomically; no-preemption means the OS can't break the cycle by reclaiming resources; circular wait is the cycle itself.

The sufficiency direction is the interesting one: if all four hold, a deadlock *can* occur. The proof is a construction. Consider a system where every process holds exactly one resource and requests exactly one more, with resources arranged so each holder's request targets another holder's resource — a functional digraph on processes where every node has out-degree 1. Any finite functional digraph contains a cycle, and following the cycle yields a circular wait. The four conditions guarantee this configuration is reachable: mutual exclusion makes the held resources exclusive, hold-and-wait makes the request pattern possible, no-preemption keeps the holdings fixed, and the cycle is the circular wait.

This constructive view is useful practically: to *prevent* deadlock, break any one condition. Lock ordering breaks circular wait (the most surgical break). Requesting all resources atomically breaks hold-and-wait. Preemption breaks no-preemption. Sharing breaks mutual exclusion. Each has a cost, which is why lock ordering is the preferred practical choice — it eliminates the cycle without constraining resource acquisition patterns.

![Training loss decay (exponential + noise floor)](assets/loss_curve.png) <!-- asset:cs_main-loss_curve.png -->

## 12. Resource Allocation Graphs: A Worked Example

Consider three processes $P_1, P_2, P_3$ and three resources $R_1, R_2, R_3$ (one instance each):

- $P_1$ holds $R_1$, requests $R_2$.
- $P_2$ holds $R_2$, requests $R_3$.
- $P_3$ holds $R_3$, requests $R_1$.

The resource allocation graph has edges $P_1 \to R_1$, $P_1 \to R_2$ (request), $P_2 \to R_2$, $P_2 \to R_3$, $P_3 \to R_3$, $P_3 \to R_1$. Since each resource has one instance, we can collapse to the *wait-for graph*: $P_1 \to P_2$ (P1 waits for R2 held by P2), $P_2 \to P_3$, $P_3 \to P_1$. The cycle $P_1 \to P_2 \to P_3 \to P_1$ confirms deadlock.

For multi-instance resources, the test is more subtle: a cycle in the resource allocation graph is *necessary but not sufficient* for deadlock. The precise condition (from Coffman et al.) is that deadlock exists iff there is a cycle in the wait-for graph *and* every process in the cycle is waiting for a resource that is (transitively) held by a process in the cycle. A cycle that includes a process waiting on a resource held by a non-cyclic process may resolve when that outside process finishes.

## 13. The Banker's Algorithm: A Worked Example

Dijkstra's Banker's algorithm maintains, for each resource type $i$:

- $\text{Total}_i$: total instances in the system.
- $\text{Available}_i$: currently free instances.
- $\text{Max}[j][i]$: process $j$'s maximum future need.
- $\text{Allocation}[j][i]$: process $j$'s current allocation.
- $\text{Need}[j][i] = \text{Max}[j][i] - \text{Allocation}[j][i]$.

A state is **safe** if there exists a sequence in which all processes can complete. The algorithm finds such a sequence greedily: repeatedly pick a process whose $\text{Need}$ can be satisfied from $\text{Available}$, hypothetically allocate, add its allocation to $\text{Available}$ when it "finishes," and continue. If all processes can be sequenced, the state is safe.

**Example.** Three processes, three resource types ($A$, $B$, $C$) with totals $(10, 5, 7)$:

| | Max (A,B,C) | Alloc (A,B,C) | Need (A,B,C) |
|---|---|---|---|
| $P_0$ | (7,4,3) | (0,1,0) | (7,3,3) |
| $P_1$ | (3,2,2) | (2,0,0) | (1,2,2) |
| $P_2$ | (9,0,2) | (3,0,2) | (6,0,0) |
| $P_3$ | (2,2,2) | (2,1,1) | (0,1,1) |
| $P_4$ | (4,3,3) | (0,0,0) | (4,3,3) |

$\text{Available} = (3, 3, 2)$. Testing safety: $P_1$'s need $(1,2,2) \le (3,3,2)$ → allocate hypothetically, $P_1$ finishes, $\text{Available}$ becomes $(3,3,2)+(2,0,0) = (5,3,2)$. Then $P_3$ need $(0,1,1) \le$ available → finishes, available becomes $(7,4,3)$. Then $P_4$ need $(4,3,3) \le$ → finishes, available $(7,4,3)$. Then $P_0$ need $(7,3,3) \le$ → finishes. All processes sequenced → safe.

Now suppose $P_4$ (currently allocated nothing) requests $(3,3,2)$ — a request its $\text{Need}$ can cover. If granted, $P_4$'s allocation becomes $(3,3,2)$ and $\text{Available}$ drops to $(0,0,0)$. The safety check then fails immediately: no process has $\text{Need} \le (0,0,0)$ — $P_0$ needs $(7,3,3)$, $P_1$ needs $(1,2,2)$, $P_2$ needs $(6,0,0)$, $P_3$ needs $(0,1,1)$, and $P_4$ still needs $(1,0,1)$. Every process is blocked waiting for resources that will never be released, because nobody can finish. The state is **unsafe**, so the Banker's algorithm *denies* the request even though the requested resources are technically free. $P_4$ must wait until some process completes and frees resources.

By contrast, a smaller request — say $P_4$ asks for only $(1,1,0)$ — leaves $\text{Available} = (2,2,2)$. Checking safety: $P_1$'s need $(1,2,2) \le (2,2,2)$ → hypothetically finishes, available becomes $(2,2,2)+(2,0,0)=(4,2,2)$; then $P_3$ need $(0,1,1) \le$ → finishes, available $(6,3,3)$; now both $P_4$'s need $(3,2,3) \le (6,3,3)$ and $P_2$'s need $(6,0,0) \le (6,3,3)$ qualify — pick $P_2$, which finishes and releases $(3,0,2)$, giving $(9,3,5)$; then $P_0$ need $(7,3,3) \le$ → finishes, available $(9,4,5)$; finally $P_4$ need $(3,2,3) \le (9,4,5)$ → finishes. All processes sequenced → safe, so the request is granted.

The point of the exercise: the Banker's algorithm is *correct* (it never grants a request that leads to an unsafe state) but *impractical* (it requires each process to declare its maximum needs in advance, which real programs cannot do). It remains the canonical illustration of deadlock *avoidance* — staying within the safe region of the state space.

## 14. Deadlock Prevention vs. Avoidance vs. Detection: Choosing

The three strategies have distinct costs:

| Strategy | Mechanism | Cost | Practicality |
|---|---|---|---|
| Prevention | Break a Coffman condition | May reduce concurrency or flexibility | Lock ordering is practical; atomic all-resources is not |
| Avoidance | Stay in safe region (Banker's) | Requires future knowledge | Impractical for general systems; used in specialized schedulers |
| Detection+Recovery | Detect cycles, kill/rollback | Detection overhead + lost work | Standard in databases; rare in kernels |

In practice, most systems combine prevention (lock ordering, timeouts) with detection (kernel lockdep, database deadlock detector) as a safety net. The hierarchy of preference: prevent by construction where possible, detect and recover where prevention is impractical.

## 15. Deadlock in Distributed Systems

Distributed deadlocks are qualitatively harder because no single node has global knowledge. A cycle may span machines, and detecting it requires either:

- **Centralized detection**: a coordinator collects wait-for edges from all nodes — simple but a single point of failure and a scalability bottleneck.
- **Edge-chasing**: initiator queries each suspected participant in turn — no central state, but $O(n)$ messages per detection.
- **Path-pushing**: each node forwards its wait-for edges to a central site incrementally — balances centralization and distribution.
- **Chandy–Misra–Haas**: probe messages chase the cycle through the system.

In practice, distributed systems rarely attempt full deadlock detection. Instead they use timeouts, retries with backoff, and careful protocol design (e.g., ordering resource requests, using leases with expiry) to make deadlocks *improbable* rather than *impossible*. A timeout converts a potential deadlock into a liveness failure that resolves itself — the requester gives up and retries, breaking the cycle.

## 16. Livelock: The Cousin of Deadlock

A livelock is often mistaken for deadlock but is mechanically different: threads are *running*, not blocked, yet make no progress. The canonical example is two people meeting in a hallway, each politely stepping aside in the same direction repeatedly — motion without progress.

In concurrent code, livelocks arise from overly polite retry logic: two threads detect contention and both back off, but their backoff is synchronized so they collide again, forever. Mutex implementations avoid this by combining spinning with blocking — a thread that fails to acquire either spins a bounded number of iterations (with exponential backoff and jitter) or sleeps on a wait queue. The jitter is essential: perfectly synchronized retries recreate the collision.

Detection differs from deadlock: a deadlock shows up in the wait-for graph as a cycle of *blocked* threads; a livelock shows up only as absence of progress — threads consuming CPU while accomplishing nothing. Practically, livelocks are caught by progress monitors, watchdogs, or liveness assertions in testing.

### 16.1 A Word on Lockdep

The Linux kernel's lockdep (lock dependency checker) is worth mentioning as a practical instance of static deadlock *prevention-by-analysis*. Lockdep tracks the order in which locks are acquired at runtime and builds a directed graph of observed lock dependencies; when a new acquisition would complete a cycle in that graph, it reports a potential deadlock — not because the cycle *will* be taken, but because the observed ordering is unsafe. This trades a small runtime cost (dependency tracking) for early detection of ordering bugs that would otherwise manifest as rare, hard-to-reproduce hangs. The same idea underlies static analyzers for user code (e.g., lock-order annotations in ThreadSanitizer-adjacent tools): deadlock prevention is ultimately a problem of enforcing a consistent global order, whether by convention, by construction, or by verification.

### 16.2 Deadlock Freedom vs. Deadlock Avoidance

A subtle distinction worth drawing: a system can be *deadlock-free* (no reachable state contains a deadlock) without being *deadlock-avoiding* (the OS never needs to check). FreeRTOS-style static allocation makes deadlock structurally impossible — if locks are never released-and-reacquired in a cycle, the wait-for graph can never close. Conversely, a system with full deadlock detection is not deadlock-free; it is deadlock-*tolerant*: deadlocks occur but are resolved. The practical hierarchy for engineers: prefer designs where deadlock is unrepresentable (static ordering, single-lock disciplines, lock-free algorithms), fall back to detection where dynamic behavior makes that impossible.

## 17. Exercises

1. **Proof.** Complete the sufficiency argument: given all four Coffman conditions, construct a reachable deadlock state for a system of $n$ processes each holding one resource.

2. **Graph analysis.** Draw the wait-for graph for the three-process example in §12 *before* $P_3$ requests $R_1$. Is the system deadlocked at that intermediate point? Explain.

3. **Banker's.** Using the tables in §13, suppose $P_4$ requests its maximum $(4,3,3)$ at once. Determine whether the resulting state is safe, and show the safety sequence or prove none exists.

4. **Design.** A transaction system must prevent deadlocks without requiring transactions to declare max needs. Propose two practical mechanisms and analyze their costs.

5. **Distributed.** Design a deadlock-avoidance scheme for a two-phase-commit protocol using timeouts. What failure modes remain, and how does 3PC differ?

## 18. Further Reading

- Coffman, Elphick & Shoshani, "System Deadlocks" (1971) — the foundational paper.
- Silberschatz, Galvin & Gagne, *Operating System Concepts*, deadlock chapters.
- Dijkstra, "Banker's Algorithm" exposition in *Communications of the ACM* and EWD notes.
- Chandy, Misra & Haas, "Distributed Deadlock Detection" (1983).
- Gray & Reuter, *Transaction Processing* — deadlock handling in database systems.
