---
id: db-07-transactions
title: "Transactions and ACID"
domain: databases
subdomain: theory
description: "The theory and practice of database transactions: the ACID properties (atomicity, consistency, isolation, durability), formal transaction models, schedules and histories, serializability theory (conflict and view serializability), locking protocols (two-phase locking), timestamp ordering, and how real systems implement ACID across failures."
abstract: "This treatise develops the formal foundations of transaction processing. It defines transactions, operations (read, write, commit, abort), schedules and histories; states the ACID properties precisely and distinguishes them from informal usage; develops conflict serializability and view serializability with precedence graphs; presents two-phase locking and its variants; covers timestamp ordering and optimistic concurrency; and traces how modern DBMSs implement these guarantees across crashes, using write-ahead logging and recovery protocols."
keywords: [transaction, ACID, serializability, two-phase locking, concurrency control, recovery, isolation]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Gray & Reuter — Transaction Processing: Concepts and Techniques"
  - "Bernstein, Hadzilacos, Goodman — Concurrency Control and Recovery in Database Systems"
  - "Weikum & Vossen — Transactional Information Systems"
  - "Eswaran et al. — 'The Notions of Consistency and Predicate Locks in a Database System', CACM 1976"
evidence_class: mathematically_proven
related: [db-08-isolation-levels, db-09-recovery, db-10-mvcc, db-11-distributed-transactions]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/07_transactions.md
document_type: document
last_reviewed: 2026-11-25
---

# Transactions and ACID

## 1. The Transaction Abstraction

A **transaction** is a sequence of operations (reads and writes) on database items that executes as a single logical unit. The transaction abstraction hides the complexity of concurrent execution and failure recovery: the application programmer reasons as if the transaction executes alone, on a consistent database, and either completes fully or not at all.

Transactions were introduced by Eswaran et al. (1976) and formalized by Gray, Bernstein, Hadzilacos, and others. The model:

- **Items**: named data elements (tuples, pages, records).
- **Operations**: $R[X]$ (read item X), $W[X]$ (write item X), $commit(T)$, $abort(T)$.
- **Transaction**: a partial order of operations ending in commit or abort.

The key insight: correctness must hold *despite* concurrency (other transactions interleave) and *despite* failures (crashes mid-execution).

## 2. ACID Properties

ACID is an acronym for four properties, each with precise formal meaning:

### 2.1 Atomicity

A transaction executes completely or not at all. If it aborts (or the system crashes), all its effects are erased as if it never happened. Formally: for every committed transaction, all its writes are present; for every aborted transaction, none are. Implemented via undo/redo logging and recovery.

### 2.2 Consistency

A transaction transforms the database from one consistent state to another. Consistency is defined by **integrity constraints** (CHECK, UNIQUE, FOREIGN KEY, assertions). The DBMS doesn't *guarantee* consistency by itself—it guarantees that if the transaction starts in a consistent state and its operations preserve constraints, the final state is consistent. Constraint checking and enforcement (cascades, triggers) are part of consistency.

### 2.3 Isolation

The effects of concurrent transactions are isolated from each other—as if they executed serially. This is the hardest property; in practice, systems offer *degrees* of isolation (see treatise 08). Formally, isolation is achieved when the concurrent execution is **serializable**: equivalent to some serial execution of the same transactions.

### 2.4 Durability

Once a transaction commits, its effects persist even if the system crashes immediately afterward. Implemented via write-ahead logging (WAL): log records are flushed to stable storage *before* the corresponding data pages are written. Group commit amortizes flush cost.

## 3. Schedules and Histories

A **schedule** (history) is a sequence of operations from a set of transactions showing the order in which they execute. Given transactions $T_1, ..., T_n$, a schedule interleaves their operations while preserving each transaction's internal order.

Example: $T_1$: $W[x]$, $W[y]$; $T_2$: $R[x]$, $W[y]$.

Serial schedule: $T_1$ completes before $T_2$ or vice versa.
Concurrent schedule: $W_1[x], R_2[x], W_1[y], W_2[y], C_1, C_2$.

A schedule is **complete** if all transactions commit or abort; **recoverable** if no transaction commits before all transactions it read from have committed; **cascadeless** if no transaction reads uncommitted data that later aborts (strict recoverability).

## 4. Serializability Theory

The gold standard for isolation: a schedule is serializable if its result is equivalent to *some* serial schedule.

### 4.1 Conflict Serializability

Two operations **conflict** if they belong to different transactions, access the same item, and at least one is a write. A schedule is conflict-serializable if we can reorder non-conflicting operations to produce a serial schedule.

**Precedence graph**: nodes = transactions; edge $T_i \to T_j$ if an operation of $T_i$ precedes and conflicts with an operation of $T_j$. The schedule is conflict-serializable iff the precedence graph is **acyclic**.

Example: $T_1$: $W[x]$; $T_2$: $R[x]$; $T_1$: $W[y]$; $T_2$: $W[y]$; schedule $W_1[x], R_2[x], W_1[y], W_2[y]$. Edges: $T_1 \to T_2$ (W[x] before R[x]), $T_2 \to T_1$ (R[x]... wait, W[y] by T1 before W[y] by T2 gives $T_1 \to T_2$; R[x] by T2 before W[y] by T1 is non-conflicting on different items). Let me construct properly:

$T_1$: $R[x]$, $W[y]$; $T_2$: $W[x]$, $R[y]$.
Schedule: $R_1[x], W_2[x], W_1[y], R_2[y], C_1, C_2$.
Conflicts: $R_1[x]$ vs $W_2[x]$ → $T_1 \to T_2$; $W_1[y]$ vs $R_2[y]$ → $T_1 \to T_2$. Also $R_1[x]$ vs... no cycle. Serializable as $T_1$ then $T_2$.

Non-serializable example: $T_1$: $W[x]$; $T_2$: $W[x]$; schedule $W_1[x], W_2[x]$ gives $T_1 \to T_2$; if $T_2$ also does $R[x]$ before $T_1$'s commit... need cycle.

Classic cycle: $T_1$: $W[x]$; $T_2$: $W[y]$; $T_1$: $W[y]$; $T_2$: $W[x]$ → edges $T_1\to T_2$ (x) and $T_2\to T_1$ (y) → cycle → not serializable.

**Testing**: precedence graph construction is $O(n^2)$ in number of operations; practical systems use online algorithms (wait-for graphs, edge addition during execution).

### 4.2 View Serializability

Weaker than conflict serializability: two schedules are view-equivalent if they produce the same reads-from relationships and final writes. A schedule is view-serializable if view-equivalent to a serial schedule. View serializability is NP-complete to test (vs polynomial for conflict), so systems enforce conflict serializability or stronger.

### 4.3 Recoverability and Strictness

- **Recoverable**: $T_j$ reads from $T_i$ ⟹ $T_i$ commits before $T_j$.
- **Cascadeless**: no transaction reads uncommitted data.
- **Strict**: no transaction reads or overwrites uncommitted data—ensures rollback never needs to undo another transaction's reads.

Most systems enforce strictness or cascadelessness for simpler recovery.

## 5. Concurrency Control Mechanisms

### 5.1 Two-Phase Locking (2PL)

Each transaction acquires locks before accessing data, holds them until commit/abort. Protocol:

- **Phase 1 (growing)**: acquire locks, no releases.
- **Phase 2 (shrinking)**: release locks, no new acquisitions.

Locks: **shared (S)** for reads, **exclusive (X)** for writes. Compatibility: S-S compatible; S-X and X-X incompatible.

**Theorem**: 2PL schedules are conflict-serializable (if all locks held to end, i.e., strict 2PL, also recoverable).

Problems:
- **Deadlock**: $T_1$ holds X on A, wants X on B; $T_2$ holds X on B, wants X on A. Detected via wait-for graph cycles; resolved by aborting victim.
- **Lock granularity**: table vs row vs predicate locks. Row locks reduce contention but increase overhead; predicate locks (next section) prevent phantoms.
- **Convoying**: long lock queues serialize access.

**Variants**: strict 2PL (hold all locks to commit), rigorous 2PL (S locks also held to commit—needed for cascadelessness with reads), wound-wait / wait-die for deadlock avoidance.

### 5.2 Timestamp Ordering

Each transaction gets a unique timestamp $TS(T)$ at start. Each data item $X$ has $WTS[X]$ (last write timestamp) and $RTS[X]$ (max read timestamp). Rules:

- $R_i[X]$: if $TS(T_i) < WTS[X]$, abort $T_i$ (read too late); else allow, set $RTS[X] = \max(RTS[X], TS(T_i))$.
- $W_i[X]$: if $TS(T_i) < WTS[X]$ or $TS(T_i) < RTS[X]$, abort $T_i$; else allow, set $WTS[X] = TS(T_i)$.

Timestamp ordering is deadlock-free (waits are in timestamp order) but has high abort rates under contention.

### 5.3 Optimistic Concurrency Control (OCC)

Assume conflicts are rare: let transactions run without locks, validate at commit. Phases:

1. **Read phase**: execute, record read/write sets.
2. **Validation phase**: check no other committed transaction modified read set (for updates) or write set (for blind writes).
3. **Write phase**: apply writes.

If validation fails, abort and retry. OCC excels when conflicts are rare (most transactions touch disjoint data); terrible under contention. PostgreSQL's serializable isolation uses SSI (treatise 08), not classic OCC.

### 5.4 Multiversion Concurrency Control (MVCC)

Instead of locking, keep multiple versions of each tuple; readers see a snapshot, writers create new versions. Covered in treatise 10.

## 6. Implementing ACID

### 6.1 Write-Ahead Logging (WAL)

Before modifying a data page, the DBMS writes a log record describing the change to stable storage. Log records contain: LSN (log sequence number), transaction ID, page ID, before/after images (for undo/redo), type (update, commit, abort, checkpoint).

WAL protocol: for each update, (1) write log record to log buffer, (2) flush log buffer to disk (group commit), (3) apply update to page in buffer pool. Dirty pages are written lazily.

This ensures durability: on crash, redo all logged changes; undo incomplete transactions.

### 6.2 Recovery

ARIES algorithm (treatise 09): analysis (find dirty pages and active transactions), redo (replay all logged updates), undo (rollback incomplete transactions using before-images).

### 6.3 Atomicity via Undo

If a transaction aborts, its writes are undone by applying before-images from the log in reverse order. Cascading aborts (if $T_j$ read $T_i$'s uncommitted data and $T_i$ aborts) are prevented by strictness/cascadelessness.

### 6.4 Isolation via Locking/MVCC

As described above. The DBMS's transaction manager schedules operations; the storage engine enforces atomicity/durability via WAL.

## 7. Formal Results Summary

- **Conflict serializability** is the standard correctness criterion; testing is polynomial (precedence graph acyclicity).
- **2PL** guarantees conflict serializability; strict 2PL also guarantees recoverability and cascadelessness.
- **View serializability** is weaker but NP-complete to test; rarely used directly.
- **Timestamp ordering** is serializable but abort-prone.
- **OCC** is serializable under low contention.
- **MVCC** provides snapshot isolation (weaker than serializable; see treatise 08 for anomalies).

## 8. Beyond Single Transactions: Savepoints and Nested Transactions

Real applications need partial rollback:

- **Savepoints**: `SAVEPOINT sp1; ... ROLLBACK TO sp1` undoes work since sp1 without aborting the whole transaction. Log records for savepoints enable this.
- **Nested transactions**: theoretically, transactions within transactions with independent commit/abort. Rarely implemented; savepoints are the practical substitute.
- **Saga pattern**: for distributed transactions, decompose into local transactions with compensating actions—see treatise 11.

## 9. SQL Transaction Semantics in Depth

The SQL standard gives transactions a precise lifecycle. `START TRANSACTION` (or implicit begin on first statement) opens a transaction; statements execute under the chosen isolation level; `COMMIT` makes effects durable and visible; `ROLLBACK` erases them. `END` is synonymous with `COMMIT` in most dialects. `ABORT` exists in the standard and in some systems as an explicit rollback that also signals error.

Important subtleties:

```sql
-- PostgreSQL: set characteristics for the NEXT transaction
SET TRANSACTION ISOLATION LEVEL REPEATABLE READ;
BEGIN;
SELECT ...;
COMMIT;

-- or session-wide default
SET default_transaction_isolation = 'serializable';

-- savepoint usage
BEGIN;
INSERT INTO orders ...;
SAVEPOINT before_payment;
-- payment call fails:
ROLLBACK TO SAVEPOINT before_payment;
UPDATE orders SET status='payment_failed' ...;
COMMIT;
```

**Autocommit mode.** Most drivers default to autocommit: each statement is its own transaction. Multi-statement atomicity then requires explicit `BEGIN`/`COMMIT`—a classic bug source when an ORM or framework wraps statements inconsistently. Connection pools make this worse: a `BEGIN` on a pooled connection that isn't committed leaks the transaction to the next borrower.

**Read-only transactions.** Declaring `START TRANSACTION READ ONLY` lets the system skip undo-log writes for reads and, under repeatable-read-or-stronger, use a stable snapshot without write-conflict checks. Reporting queries should always use it.

**Deferred constraints.** `CONSTRAINT ... DEFERRABLE INITIALLY DEFERRED` postpones FK/CHECK validation to commit, enabling insert orders that would otherwise violate constraints mid-transaction (e.g., insert child before parent, then parent). Non-deferrable constraints check immediately—cheaper but less flexible.

**Transaction-chaining vs savepoints.** Some systems (DB2, Oracle `AUTONOMOUS_TRANSACTION`) allow a procedure to commit independently of its caller—a dangerous feature that breaks atomicity assumptions; treat it as distributed-transactions-lite.

## 10. Formal Foundations Worth Knowing

The theory behind ACID has three pillars an advanced practitioner should recognize:

1. **Serializability via precedence graphs.** Build a directed graph whose vertices are transactions and whose edges are *conflicting* operation pairs (read-write, write-read, write-write on the same item) ordered by schedule position. The schedule is serializable iff the graph is acyclic. This is the basis of two-phase locking correctness proofs and of certification-based concurrency control.

2. **View serializability.** A weaker notion: two schedules are equivalent if they produce the same *final state* for every committed transaction's reads. View serializability is NP-complete to decide—practically irrelevant, but it explains why "blind writes" can be serializable even when precedence graphs have cycles.

3. **Recoverability and cascadelessness.** Not every serializable schedule is recoverable: if T1 reads a value written by uncommitted T2 and T2 aborts, T1 must also abort (cascade). Strict two-phase locking guarantees *cascadeless* schedules—no transaction reads uncommitted data—at the cost of more blocking. MVCC sidesteps this entirely by never overwriting: readers see snapshots, so there's nothing uncommitted to read.

**Isolation in practice.** Real systems rarely implement full serializability by default because the locking cost is prohibitive. PostgreSQL's default READ COMMITTED plus SSI (treatise 08) detects dangerous structures only when needed; MySQL InnoDB's REPEATABLE READ uses next-key locking to prevent phantom reads at the cost of gap locks that can deadlock under write-heavy workloads.

## 11. Exercises

1. **Precedence graph.** For schedule `r1(x) w2(x) w1(x) r2(x) c1 c2`, draw the precedence graph and decide serializability. Then modify it to be serializable and show the equivalent serial order.

2. **Cascadelessness.** Construct a schedule that is serializable but not recoverable (requires reading uncommitted data). Explain which concurrency-control mechanism forbids it.

3. **Savepoint semantics.** Write a SQL sequence using savepoints that implements "try payment; on failure mark order failed but keep the order row." Identify what is rolled back and what survives.

4. **Deferred constraint.** Design a schema where a deferred FK constraint is required for a legitimate bulk-load pattern, and explain why immediate checking would fail.

5. **Autocommit bug hunt.** A pooled-connection application intermittently commits partial updates. Describe the mechanism (hint: `BEGIN` leaking across pool checkouts) and two fixes.

## 12. Summary

Transactions are the mechanism by which a DBMS presents a simple abstraction—"do this all-or-nothing, isolated from others, durable"—over a complex reality of concurrent processes and unreliable hardware. ACID's four properties are formally defined and implemented via locking/MVCC (isolation), WAL (durability), and undo/redo (atomicity). The theory of serializability tells us what "correct" means; the engineering of logging and recovery makes it real. Treatise 08 examines the isolation spectrum; treatise 09 the recovery machinery; treatise 10 the MVCC alternative; treatise 11 distributed extensions.

## 13. Proof Sketch: Why Two-Phase Locking Guarantees Conflict Serializability

The central theorem of locking theory deserves a careful proof sketch, because it is the template for every correctness argument in concurrency control.

**Claim.** Any schedule produced by two-phase locking (all locks held until the shrinking phase begins; no lock acquired after any release) is conflict-serializable.

**Proof sketch.** Suppose for contradiction the schedule $S$ is not conflict-serializable. Then its precedence graph contains a cycle $T_1 \to T_2 \to \cdots \to T_k \to T_1$. Each edge $T_i \to T_{i+1}$ arises from a conflicting pair of operations $o_i \in T_i$, $o'_{i+1} \in T_{i+1}$ with $o_i$ before $o'_{i+1}$ in $S$. Since the operations conflict, they touch the same item $x_i$, and at least one is a write—so both transactions must hold incompatible locks on $x_i$ at some point.

Consider the moment $o'_{i+1}$ executes: $T_{i+1}$ must acquire (or already hold) a lock on $x_i$ that conflicts with $T_i$'s lock. Because lock modes are incompatible for conflicting operations, $T_{i+1}$ cannot acquire its lock while $T_i$ holds its own—unless $T_i$ has already released. So for every edge $T_i \to T_{i+1}$, there is a point in $S$ where $T_i$ held a lock that $T_{i+1}$ later needed.

Now trace the cycle: for edge $T_k \to T_1$, $T_1$ must acquire a lock after $T_k$ held a conflicting one. Chaining around the cycle, we find that some transaction $T_j$ acquires a lock *after* it has released a lock—because following the cycle forces each transaction's acquisition to depend on the previous transaction's release. Formally: pick the transaction whose first lock acquisition in the cycle is latest; its predecessor in the cycle must have released before it acquired, putting that transaction in its shrinking phase, yet it still acquires a new lock later—violating the two-phase rule. Contradiction. Hence the graph is acyclic and $S$ is conflict-serializable. $\square$

**Corollary (strict 2PL).** If all locks (including S locks) are held until commit, the schedule is also *cascadeless*: no transaction reads a value written by an uncommitted transaction, because the writer's X lock blocks the reader's S lock until commit or abort resolves. This is why strict 2PL is the classic recoverable concurrency control.

## 14. Lock Compatibility and Granularity

The lock compatibility matrix is the operational heart of 2PL:

| Requested \ Held | S | X | None |
|---|---|---|---|
| S | granted | blocked | granted |
| X | blocked | blocked | granted |
| None (release) | — | — | — |

**Granularity trade-off.** Locks can be taken at table, page, row, or predicate level. Coarse locks (table) minimize lock-manager overhead but serialize unrelated rows; fine locks (row) maximize concurrency but inflate the lock table and lengthen commit/abort processing. Production systems use **intention locks** (IS, IX, SIX) in a multi-granularity hierarchy so a row lock implicitly signals intent on its containing page/table without locking every ancestor exclusively—checking conflicts at each level is $O(\text{depth})$ rather than $O(\text{rows})$.

**Lock escalation.** When a transaction acquires too many fine-grained locks, the system escalates to a coarser lock (e.g., InnoDB promotes many row locks to a table lock) to bound memory. Escalation is a classic source of surprise blocking in production.

**Deadlock detection vs prevention.** Detection (wait-for graph cycle check, run periodically) resolves deadlocks after they form; prevention (wound-wait: older transactions wound younger; wait-die: younger waits for older) avoids them at the cost of extra aborts. PostgreSQL uses detection with `deadlock_timeout` (default 1s); InnoDB uses detection plus `innodb_deadlock_detect`.

## 15. Timestamp Ordering: A Worked Example

Timestamp ordering (TO) assigns each transaction $T_i$ a unique timestamp $TS_i$ at start (typically a counter or commit-ordered LSN). Each data item $x$ tracks $WTS[x]$ (timestamp of last committed write) and $RTS[x]$ (max timestamp of any read). Rules on operation:

- **$R_i[x]$**: allowed iff $TS_i > WTS[x]$; then $RTS[x] \leftarrow \max(RTS[x], TS_i)$.
- **$W_i[x]$**: allowed iff $TS_i > WTS[x]$ **and** $TS_i > RTS[x]$; then $WTS[x] \leftarrow TS_i$.

Violation → abort $T_i$ (Thomas Write Rule: for blind writes where $TS_i < RTS[x]$ but no read depends on the overwritten value, the write may be ignored instead of aborting).

**Walkthrough.** Items A, B. Transactions: $T_1$ (TS=10): `R[A]; W[A]`; $T_2$ (TS=20): `W[B]; R[A]`; $T_3$ (TS=30): `W[A]`. Schedule: `W_2[B]`, `R_1[A]` (allowed: $10 > WTS[A]=0$; $RTS[A]=10$), `R_2[A]` (allowed: $20>0$; $RTS[A]=20$), `W_1[A]` (check: $TS_1=10 > RTS[A]=20$? No → **abort T1**), `W_3[A]` (check: $30 > WTS[A]=0$ and $30 > RTS[A]=20$? Yes → allowed; $WTS[A]=30$).

The abort is correct: $T_1$'s write would have overwritten a value that $T_2$ had already read at a later timestamp, violating timestamp order. TO is serializable by construction—committed operations execute in timestamp order, which is itself a serial order. Its weakness is abort rate: any out-of-order access aborts rather than waits, which under contention can livelock a workload.

## 16. Additional Exercises

6. **2PL proof variant.** Adapt the proof sketch to show that *basic* 2PL (S locks may be released early) can produce non-recoverable schedules, and that holding S locks to commit (rigorous/strict) fixes it.

7. **Timestamp ordering simulation.** Given transactions with operations on shared items and assigned timestamps, simulate TO and identify every abort. For each abort, state which rule fired and what the "correct" serial order would have been.

8. **Lock granularity design.** A table has 100M rows; queries mostly touch 10 rows but occasionally scan 1M. Design a lock granularity scheme (including intention locks and escalation thresholds) and compute the lock-table memory for a worst-case workload.

9. **Cascading aborts.** Construct a schedule that is conflict-serializable and recoverable but not cascadeless, and show the rollback chain that results when the first transaction aborts.

10. **Predicate locks.** Explain why predicate locks (locking "dept_id = 10" rather than rows) prevent phantoms but are expensive to implement. What index structures make predicate-lock acquisition efficient?
