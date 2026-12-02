---
id: db-08-isolation-levels
title: "Isolation Levels and Concurrency Anomalies"
domain: databases
subdomain: theory
description: "The spectrum of transaction isolation: ANSI SQL isolation levels (READ UNCOMMITTED through SERIALIZABLE), the phenomena they permit (dirty read, non-repeatable read, phantom), stronger models (snapshot isolation, serializable snapshot isolation), and the anomalies that arise even under supposedly strong guarantees (write skew, lost update). Includes practical guidance for choosing isolation levels in production."
abstract: "This treatise maps the isolation landscape from weakest to strongest. It defines the three classical phenomena (dirty read, fuzzy/non-repeatable read, phantom) and shows how ANSI levels map to them; introduces snapshot isolation and its write-skew anomaly; explains serializable snapshot isolation (SSI) as implemented by PostgreSQL and others; covers predicate locking and index-range locks needed to prevent phantoms; and provides practical recommendations for selecting isolation levels in OLTP systems, including the performance cost of each level and how to detect and mitigate anomalies."
keywords: [isolation levels, serializable, snapshot isolation, write skew, phantom, dirty read, SSI, predicate locking]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Berenson et al. — 'A Critique of ANSI SQL Isolation Levels', SIGMOD 1995"
  - "Cahill, Röhm, Fekete — 'Serializable Isolation for Snapshot Databases', SIGMOD 2008"
  - "Ports & Grittner — 'Serializable Snapshot Isolation in PostgreSQL', VLDB 2012"
  - "PostgreSQL, MySQL/InnoDB, Oracle, SQL Server documentation"
evidence_class: officially_specified
related: [db-07-transactions, db-10-mvcc, db-04-query-processing]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/08_isolation_levels.md
document_type: document
last_reviewed: 2026-11-25
---

# Isolation Levels and Concurrency Anomalies

## 1. The Problem Isolation Solves

Without isolation, concurrent transactions see each other's intermediate states: one transaction reads values another hasn't committed, or two transactions update the same data and one's work is lost. Isolation levels define *how much* interleaving is permitted. The trade-off is always the same: stronger isolation gives simpler reasoning but less concurrency (more blocking, more aborts, more retries); weaker isolation gives more concurrency but more anomalies the application must handle.

## 2. The Classical Phenomena

Berenson et al. (1995) defined the anomalies that isolation levels prevent:

### 2.1 Dirty Read

$T_1$ modifies item X but hasn't committed; $T_2$ reads X and sees the uncommitted value. If $T_1$ then aborts, $T_2$ has read data that never existed—a "dirty" read. Prevented by requiring $T_2$ to wait for $T_1$'s commit/abort, or by MVCC (readers see last committed version).

### 2.2 Fuzzy Read / Non-Repeatable Read

$T_1$ reads X, $T_2$ modifies and commits X, $T_1$ reads X again and sees a different value. Within a single transaction, a value changed—non-repeatable. Prevented by holding read locks to end of transaction (strict 2PL) or MVCC snapshots.

### 2.3 Phantom

$T_1$ executes a predicate query (e.g., `WHERE dept_id = 10`), $T_2$ inserts a new row matching the predicate and commits, $T_1$ re-executes the query and sees a "phantom" new row. Phantoms require predicate or range locking to prevent; row-level locks don't help because no existing row is locked.

### 2.4 Lost Update

$T_1$ and $T_2$ both read X=100, both write X=200. One update is lost. Prevented by locking the row for write before reading (SELECT FOR UPDATE) or by atomic `UPDATE x = x + delta`.

### 2.5 Write Skew

$T_1$ and $T_2$ each read a set of rows, each writes a different row such that the combined result violates a constraint neither transaction alone would violate. Example: two doctors on call; each checks "am I the only one on call?" reads the other's status, both decide to go off duty. Neither locks the row the other reads→writes. Prevented only by serializable isolation or application-level constraints (e.g., `CHECK` with locking reads, or serializable transactions).

## 3. ANSI SQL Isolation Levels

The SQL standard defines four levels based on which phenomena they *permit*:

| Level | Dirty Read | Non-Repeatable Read | Phantom |
|---|---|---|---|
| READ UNCOMMITTED | Permitted | Permitted | Permitted |
| READ COMMITTED | Prevented | Permitted | Permitted |
| REPEATABLE READ | Prevented | Prevented | Permitted* |
| SERIALIZABLE | Prevented | Prevented | Prevented |

*Note: the ANSI definition of REPEATABLE READ only requires preventing non-repeatable reads of *existing* rows; phantoms are technically permitted. However, many implementations (PostgreSQL's SSI aside, InnoDB, Oracle) actually prevent phantoms at REPEATABLE READ through next-key/predicate locking—this is stronger than the standard requires.

### 3.1 READ UNCOMMITTED

Transactions can read uncommitted data. Rarely used; useful only for approximate analytics where dirty reads are acceptable. Most systems implement it as READ COMMITTED anyway (SQL Server, PostgreSQL treat READ UNCOMMITTED as READ COMMITTED for locking; they don't actually allow dirty reads except via `NOLOCK` hints in SQL Server).

### 3.2 READ COMMITTED

The default in most systems (PostgreSQL, Oracle, SQL Server, DB2). Each statement sees a snapshot of committed data as of statement start. Within a statement, the view is consistent; across statements, it can change. Prevents dirty reads but allows non-repeatable reads and phantoms *within* a transaction.

PostgreSQL implements READ COMMITTED with per-statement snapshots: each query gets a new snapshot showing all transactions committed before the query began. This means `SELECT` in a loop can see different data each iteration.

### 3.3 REPEATABLE READ

Each transaction sees a snapshot as of transaction start; all reads within the transaction see the same data. Prevents non-repeatable reads. Phantom handling varies:

- **PostgreSQL**: REPEATABLE READ uses SSI-like predicate locking? No—PostgreSQL's REPEATABLE READ is snapshot isolation: it prevents non-repeatable reads but **allows phantoms** (a new row inserted by another committed transaction won't appear in your snapshot, but a predicate re-evaluation might see it if... actually in PostgreSQL REPEATABLE READ, phantoms are prevented because the snapshot is fixed at transaction start—new rows committed after snapshot aren't visible at all). Wait—PostgreSQL REPEATABLE READ does NOT prevent write skew or serialization anomalies; it provides snapshot isolation. Phantoms in the ANSI sense (seeing a row that wasn't there) are prevented because the snapshot is fixed; but a transaction can still have a predicate match a different set of rows than another transaction expects, leading to write skew.

Actually, PostgreSQL's REPEATABLE READ = Snapshot Isolation. It prevents dirty reads and non-repeatable reads, and because the snapshot is fixed, phantoms as defined by ANSI (new rows appearing in re-queries) cannot be seen—the snapshot doesn't change. However, PostgreSQL docs note that REPEATABLE READ can still produce serialization anomalies (write skew) and can throw `could not serialize access due to concurrent update` for certain update conflicts.

- **MySQL/InnoDB**: REPEATABLE READ uses next-key locking (record locks + gap locks) to prevent phantoms—stronger than ANSI requires.
- **Oracle**: doesn't have true REPEATABLE READ; offers SERIALIZABLE (which is actually snapshot isolation in Oracle's implementation!) and READ COMMITTED as the only real levels.

### 3.4 SERIALIZABLE

The strongest level: transactions appear to execute one at a time. Prevents all phenomena including phantoms and write skew. Implementation varies:

- **Locking-based**: strict 2PL with predicate/range locks held to commit. Simple but low concurrency.
- **SSI (Serializable Snapshot Isolation)**: PostgreSQL 9.1+, used for SERIALIZABLE. Tracks read/write dependencies; aborts transactions that could form dangerous structures. See treatise below.
- **True serializable MVCC**: some systems (e.g., FoundationDB, Calvin) achieve serializability via deterministic scheduling or OCC validation.

## 4. Snapshot Isolation and SSI

### 4.1 Snapshot Isolation (SI)

Each transaction reads from a snapshot taken at transaction start (or first statement). Writes create new versions; readers see the latest committed version as of their snapshot. Two concurrent transactions can both read the same snapshot and both write different rows—**write skew** is possible.

SI prevents dirty reads and non-repeatable reads, and (because snapshots are fixed) prevents phantoms in the ANSI sense. But it does NOT prevent write skew or other serialization anomalies.

### 4.2 Serializable Snapshot Isolation (SSI)

Cahill, Röhm, Fekete (2008) proposed SSI: track read/write dependencies between transactions; detect "dangerous structures" (two adjacent rw-antidependencies with a committed pivot) and abort one transaction to break the cycle. PostgreSQL implements SSI for SERIALIZABLE isolation.

SSSI performance: under low contention, overhead is ~5–10%; under high contention, abort rates rise. PostgreSQL's `track_commit_timestamp` and predicate lock tables (`pg_locks` shows `predicate` locktype) manage this.

### 4.3 Predicate and Range Locking

To prevent phantoms under locking-based serializable, the DBMS must lock not just existing rows but the *range* where new rows could appear. Techniques:

- **Next-key locks** (InnoDB): lock the record and the gap before it.
- **Predicate locks** (PostgreSQL SSI, Oracle serializable): lock the predicate itself (e.g., "dept_id = 10"), not individual rows.
- **Index-range locks** (SQL Server serializable): lock key ranges in indexes.
- **Gap locks** (MySQL): lock the gap between index records.

## 5. Choosing an Isolation Level

Practical guidance:

| Workload | Recommended Level | Rationale |
|---|---|---|
| Read-heavy analytics | READ COMMITTED | Minimal overhead; dirty reads impossible anyway |
| OLTP with simple updates | READ COMMITTED | Default; sufficient for most apps |
| Financial transactions, inventory | SERIALIZABLE or SI+checks | Prevent write skew; accept retry overhead |
| Long-running reports | REPEATABLE READ or SI | Consistent snapshot without blocking writers |
| Queue-like workloads | READ COMMITTED + SELECT FOR UPDATE | Explicit locking where needed |

**PostgreSQL defaults**: READ COMMITTED. For SERIALIZABLE, expect `40001 could not serialize access` errors—applications must retry. The `default_transaction_isolation` parameter sets the default.

**MySQL/InnoDB defaults**: REPEATABLE READ (stronger than most). `innodb_locks_unsafe_for_binlog` is deprecated; binlog requires ROW format for consistency.

**Oracle**: READ COMMITTED is the only real level; SERIALIZABLE is actually snapshot isolation (doesn't prevent all anomalies); SERIALIZABLE + `ORA-08177` errors possible.

**SQL Server**: READ COMMITTED with RCSI (Read Committed Snapshot Isolation) as an option—uses row versioning to avoid blocking readers. SNAPSHOT isolation also available.

## 6. Detecting and Mitigating Anomalies

- **Lost update**: use `UPDATE ... SET x = x + 1` (atomic) or `SELECT ... FOR UPDATE`.
- **Write skew**: use SERIALIZABLE, or enforce constraint via `CHECK` + locking read, or use advisory locks, or redesign (e.g., single-row counter).
- **Phantom**: use SERIALIZABLE, or `SELECT ... FOR UPDATE` on a sentinel row, or serializable range.
- **Non-repeatable read**: use REPEATABLE READ or SI.

Monitoring: PostgreSQL `pg_stat_database` shows `xact_rollback` vs `xact_commit`; serialization failures appear as `serialization_failure` in logs. SQL Server `sys.dm_tran_locks` shows lock waits.

## 7. Performance Implications

Stronger isolation costs:

- **Blocking**: readers wait for writers (READ COMMITTED) or writers wait for readers (REPEATABLE READ with locking).
- **Aborts**: SERIALIZABLE/SSI aborts ~5–15% under contention; requires retry logic.
- **Lock overhead**: predicate locks are expensive; gap locks can cause deadlocks.
- **Memory**: MVCC version chains consume space; long transactions prevent vacuum cleanup.

The trend in modern systems: default to weaker isolation (READ COMMITTED or SI) for performance, escalate to SERIALIZABLE only for transactions that need it, and handle anomalies in application code where possible.

## 8. The Anomaly Matrix

The cleanest way to internalize isolation levels is a matrix of phenomena × guarantees. P1–P4 are the Berenson phenomena (dirty read, fuzzy read, phantom, lost update class variants); G1–G2 are write-skew class anomalies introduced by snapshot isolation.

| Isolation level | Dirty read (P1) | Non-repeatable read (P2) | Phantom (P3) | Lost update | Write skew (G-single) | Read-only txn anomaly |
|---|---|---|---|---|---|---|
| READ UNCOMMITTED | allowed | allowed | allowed | allowed | allowed | allowed |
| READ COMMITTED (locking) | prevented | allowed | allowed | prevented | allowed | n/a |
| REPEATABLE READ (locking, strict 2PL) | prevented | prevented | prevented | prevented | prevented | prevented |
| SNAPSHOT ISOLATION (PostgreSQL RR default, Oracle SI, InnoDB RR ≈ SI+next-key) | prevented | prevented | *allowed unless next-key locks* | prevented (first-committer-wins) | **allowed** | allowed (SI RO anomaly) |
| SERIALIZABLE (locking) | prevented | prevented | prevented | prevented | prevented | prevented |
| SERIALIZABLE (SSI, PostgreSQL) | prevented | prevented | prevented | prevented | prevented (aborts) | prevented |

Two entries deserve emphasis:

- **PostgreSQL's REPEATABLE READ is really snapshot isolation**—it does *not* prevent phantoms (P3) because snapshots don't see new rows committed after snapshot time. Only SERIALIZABLE does.
- **MySQL InnoDB's REPEATABLE READ adds next-key locking**, which *does* prevent phantoms by locking index gaps—but at the cost of deadlocks and reduced concurrency. It is stronger than PostgreSQL's RR in phantom terms, weaker in write-skew terms (InnoDB RR does not detect write skew; it just blocks or produces serialization failures under certain interleavings).

## 9. Demonstrating Anomalies in SQL

Concrete reproductions make the abstract phenomena tangible. Setup:

```sql
CREATE TABLE accounts (id INT PRIMARY KEY, balance INT);
INSERT INTO accounts VALUES (1, 100), (2, 100);
```

**Lost update under READ COMMITTED (naive read-modify-write):**

```sql
-- Txn A                    -- Txn B
BEGIN;                      BEGIN;
SELECT balance FROM accounts WHERE id=1;   -- reads 100
                            SELECT balance FROM accounts WHERE id=1; -- reads 100
UPDATE accounts SET balance = balance - 30 WHERE id=1;  -- writes 70
                            UPDATE accounts SET balance = balance - 40 WHERE id=1; -- writes 60
COMMIT;                     COMMIT;
-- Final balance: 60. One update lost: expected 30.
```

The fix is `UPDATE accounts SET balance = balance - 30 WHERE id=1` executed atomically (single statement, row lock held to commit) or `SELECT ... FOR UPDATE`. This is why "read-modify-write in application code" is the #1 source of lost updates even at READ COMMITTED.

**Write skew under snapshot isolation:**

```sql
-- Constraint: sum(balance) >= 0 must hold.
-- Txn A reads account 1 (100), Txn B reads account 2 (100).
-- A: UPDATE accounts SET balance = balance - 80 WHERE id=1;  -- 1→20
-- B: UPDATE accounts SET balance = balance - 80 WHERE id=2;  -- 2→20
-- Both commit under SI: final sum = 40, but each txn "saw" sum=200 and
-- believed the invariant safe. SI allows it; SERIALIZABLE (SSI) aborts one.
```

**Phantom under PostgreSQL REPEATABLE READ:**

```sql
-- Txn A (RR): BEGIN; SELECT COUNT(*) FROM orders WHERE status='new'; -- 5
-- Txn B: INSERT INTO orders ... status='new'; COMMIT;
-- Txn A: SELECT COUNT(*) FROM orders WHERE status='new'; -- still 5 (snapshot)
-- The new row is simply invisible for the life of Txn A. Under SQL-standard
-- REPEATABLE READ (predicate locks / next-key locks, e.g. InnoDB) Txn B's
-- INSERT would have *blocked* until A commits — no phantom, but lock coupling.
-- Under PostgreSQL's snapshot-based RR, B commits freely and A sees a stable
-- but stale count. Both are "repeatable reads"; they differ on P3.
```

## 10. Exercises

1. **Matrix verification.** Using the anomaly matrix, determine which level first prevents each phenomenon: (a) dirty read; (b) non-repeatable read; (c) phantom; (d) write skew. Explain why write skew requires SERIALIZABLE even though it involves only reads-then-writes on *different* rows.

2. **Lost-update fix.** Rewrite the lost-update example using `SELECT ... FOR UPDATE` and again using a single atomic `UPDATE`. State the isolation level at which each is safe.

3. **PostgreSQL vs MySQL phantom.** Explain why `SELECT COUNT(*)` in a REPEATABLE READ transaction can return different results in PostgreSQL vs MySQL InnoDB for the same interleaving, and which is "correct" per SQL standard.

4. **SSI abort handling.** Write pseudocode for a retry loop that handles `SQLSTATE 40001` (serialization_failure) with exponential backoff and a max-attempts cap. Identify which errors should *not* be retried.

5. **Choosing a level.** For each workload — (a) read-heavy dashboard; (b) bank transfer ledger; (c) inventory reservation; (d) session store — recommend an isolation level and justify in one sentence each.

## 11. Summary

Isolation levels are a spectrum from "anything goes" to "strict serializability." The ANSI levels are a historical artifact; modern systems offer richer models (SI, SSI, RCSI) that better match workload needs. The key insight from Berenson et al. remains true: no isolation level is universally correct—the application must understand which anomalies it can tolerate and choose accordingly. Treatise 10 develops MVCC, the mechanism that makes snapshot-based isolation practical; treatise 07 covers the underlying transaction theory.

## 12. SSI Mechanics: rw-Antidependencies and Dangerous Structures

Serializable Snapshot Isolation achieves serializability *without* blocking, by detecting the conflict patterns that could produce non-serializable executions. The machinery:

**Dependency tracking.** SSI records three kinds of edges between concurrent transactions:

- **rw-antidependency** $T_i \xrightarrow{rw} T_j$: $T_i$ *read* a version of a row that $T_j$ subsequently *overwrote* (i.e., $T_j$'s write is invisible to $T_i$'s snapshot, but would have been visible had $T_i$ started later). This is the dangerous edge—it means the two transactions disagree about what the row contained.
- **wr-dependency** $T_i \xrightarrow{wr} T_j$: $T_j$ read a version written by $T_i$ (normal read-from).
- **ww-dependency** $T_i \xrightarrow{ww} T_j$: both wrote the same row; first-committer-wins resolves the conflict.

**The dangerous structure.** A cycle in the serialization graph requires at least two adjacent rw-antidependencies with a committed transaction in the middle: $T_1 \xrightarrow{rw} T_2 \xrightarrow{rw} T_3$ where $T_2$ commits before the others resolve. Intuitively, $T_2$ "pivoted" on stale reads: it read something $T_1$ overwrote and wrote something $T_3$ reads stale-ly. SSI aborts one of the three (typically the one still running when the structure completes) with `could not serialize access`.

**Why this is cheap.** Most rw-antidependencies never form dangerous structures—the middle transaction usually aborts or the pattern doesn't close. SSI keeps only *pivot candidates* (transactions with both incoming and outgoing rw edges) in a small in-memory table; under low contention the table stays tiny and overhead is a few percent. Under high contention it grows and abort rates rise—the honest cost of true serializability.

**Worked example (write skew).** Two-on-call rule: `T_A` reads Dr. Smith's status (on duty), decides to go off duty and writes own status; `T_B` symmetrically reads Dr. Jones's status. Both read rows the other later overwrites → $T_A \xrightarrow{rw} T_B$ and $T_B \xrightarrow{rw} T_A$ (two rw edges in opposite directions on different rows). Whichever commits second completes a dangerous structure with the first as pivot → SSI aborts it. Under plain snapshot isolation, both commit and both doctors go off duty simultaneously.

## 13. Serialization Anomalies Beyond Write Skew

Write skew is the famous SI anomaly, but it is not the only one. The full Berenson/Cahill anomaly catalog includes:

- **Read-only transaction anomaly**: a read-only transaction under SI can observe a state that never existed in any serial execution—even though it wrote nothing. Example: $T_r$ reads row X (sees version from $T_1$) and row Y (sees version from $T_2$), where $T_1$ and $T_2$ are concurrent and their combined state is impossible serially. SSI prevents this too; plain SI does not.
- **Write-write skew / lost update variants**: first-committer-wins catches direct write-write conflicts on the same row, but skew across *different* rows (write skew) slips through.
- **Long fork**: $T_1$ writes X, $T_2$ reads X-then-Y while $T_3$ writes Y—three-transaction cycles that SSI's pivot rule still catches as long as the dangerous structure forms.

The general lesson: **snapshot isolation ≠ serializability**, and the gap is precisely the set of executions containing an rw-antidependency cycle. SSI closes the gap dynamically; locking-based SERIALIZABLE closes it statically at the cost of blocking.

## 14. Additional Exercises

6. **SSI trace.** Given three transactions with reads and writes on rows A, B, C, construct an execution containing $T_1 \xrightarrow{rw} T_2 \xrightarrow{rw} T_3$ with $T_2$ committed. Show which transaction SSI aborts and at which step the dangerous structure is detected.

7. **Read-only anomaly.** Construct a concrete SQL scenario demonstrating the read-only transaction anomaly under snapshot isolation. Verify it is prevented under SERIALIZABLE.

8. **Level audit.** A schema has tables `accounts` and `ledger`. List which anomalies each of READ COMMITTED, REPEATABLE READ (PostgreSQL), and SERIALIZABLE permits for (a) balance updates, (b) report generation, (c) audit-log inserts. Justify each cell.

9. **Retry design.** Design an application retry policy for serialization failures (`40001`) that is safe for non-idempotent operations: when is blind retry wrong, and what must the application do instead (e.g., re-execute the whole transaction body, not just the failed statement)?

10. **Cost-benefit analysis.** Estimate the throughput cost of SERIALIZABLE vs READ COMMITTED for an OLTP workload with 5% write-write conflict rate. When does the correctness guarantee outweigh the abort/retry overhead?
