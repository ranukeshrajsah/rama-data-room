---
id: db-10-mvcc
title: "Multiversion Concurrency Control"
domain: databases
subdomain: internals
description: "Multiversion concurrency control (MVCC): maintaining multiple versions of each tuple so readers never block writers and vice versa. Covers version chain storage, visibility rules and snapshot semantics, vacuum and garbage collection, index interaction, and the trade-offs (space overhead, write amplification, anomaly windows) that make MVCC the dominant concurrency control strategy in modern OLTP systems."
abstract: "This treatise develops MVCC as an alternative to locking for concurrency control. It explains how PostgreSQL stores tuple versions (xmin/xmax, ctid chains), how visibility is determined by comparing transaction IDs against the snapshot (xmin, xmax, xip_list), and how vacuum reclaims dead versions. It contrasts PostgreSQL's heap-only MVCC with InnoDB's undo-log MVCC and Oracle's undo-segment MVCC. It analyzes MVCC's strengths (non-blocking reads, snapshot isolation) and weaknesses (version chain bloat, vacuum pressure, index bloat, serialization anomalies). Practical guidance covers tuning autovacuum, HOT updates, and avoiding long transactions that pin old versions."
keywords: [MVCC, multiversion, snapshot isolation, vacuum, version chain, xmin xmax, undo log, HOT update]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Bernstein & Goodman — 'Multiversion Concurrency Control', TODS 1983"
  - "Ports & Grittner — 'Serializable Snapshot Isolation in PostgreSQL', VLDB 2012"
  - "PostgreSQL MVCC documentation and internals"
  - "InnoDB MVCC documentation (MySQL)"
evidence_class: widely_accepted_practice
related: [db-07-transactions, db-08-isolation-levels, db-09-recovery]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/10_mvcc.md
document_type: document
last_reviewed: 2026-11-25
---

# Multiversion Concurrency Control

## 1. The Idea

Locking-based concurrency control serializes access: readers block writers, writers block readers. For OLTP workloads with mixed reads and writes, this creates contention. **Multiversion concurrency control (MVCC)** takes a different approach: instead of locking, each update creates a *new version* of the tuple; old versions are retained so readers can see a consistent snapshot without blocking.

The key insight: most transactions only read or write a small fraction of data; keeping multiple versions lets readers proceed without waiting for writers and writers proceed without waiting for readers. The cost is storage overhead (multiple versions coexist) and complexity (version chains, garbage collection).

## 2. How MVCC Works

### 2.1 PostgreSQL's Heap-Only MVCC

PostgreSQL stores multiple versions of each tuple directly in the heap. Each tuple header contains:

- **xmin**: transaction ID that inserted this version.
- **xmax**: transaction ID that deleted/updated this version (or 0 if still visible).
- **cmin/cmax**: command IDs within the transaction (for intra-transaction visibility).
- **ctid**: physical location (page, slot) of this tuple version.
- **t_ctid**: pointer to the next version in the update chain.
- **infomask**: flags (HEAP_XMAX_COMMITTED, HEAP_XMAX_INVALID, etc.).

When a tuple is updated, PostgreSQL creates a new version on the same page (if space allows—**HOT update**) or a different page, links them via `t_ctid`, and marks the old version's `xmax` with the updating transaction ID.

**Visibility rule**: a version is visible to transaction $T$ if:
- `xmin` is committed and `xmin < T.xid` (inserted before $T$ started), AND
- `xmax` is 0 or `xmax >= T.xid` or `xmax` is aborted (not deleted before $T$ started), AND
- `xmin` is not in $T$'s snapshot's in-progress list.

The snapshot is `(xmin, xmax, xip_list)`: lowest active xid, highest completed xid, list of in-progress xids. A version is visible if its `xmin` is committed, `xmin < snapshot.xmax`, and `xmin` is not in `xip_list`; and its `xmax` is 0, aborted, or `>= snapshot.xmin`.

### 2.2 InnoDB's Undo-Log MVCC

MySQL/InnoDB stores only the *latest* committed version in the clustered index; old versions are stored in the **undo log** as before-images. Readers reconstruct old versions by applying undo records.

- **Read view**: snapshot of active transaction IDs at read time.
- **Visibility**: a version is visible if its `trx_id` < read_view.low_limit_id and not in `trx_ids` (active list), or `trx_id` is own transaction.
- **Rollback**: undo log contains before-images; rollback applies them in reverse.
- **Purge**: background thread removes undo records no longer needed by any read view.

InnoDB's approach keeps the main table compact but makes historical reads slower (must traverse undo chain). PostgreSQL's approach makes historical reads fast (follow version chain in heap) but table bloat is the cost.

### 2.3 Oracle's Undo-Segment MVCC

Similar to InnoDB: latest version in table, before-images in undo segments. Oracle's `ORA-01555 snapshot too old` error occurs when undo is overwritten before a long-running query finishes—undo retention is finite.

## 3. Version Chains and Visibility

When a tuple is updated multiple times, a chain forms:

```
v1 (xmin=10, xmax=15) → v2 (xmin=15, xmax=20) → v3 (xmin=20, xmax=0)
```

A reader with snapshot `xmax=18` sees v2 (xmin=15 < 18, xmax=20 >= 18 means v2 not deleted before snapshot). A reader with snapshot `xmax=22` sees v3.

Index entries point to the *latest* version's ctid; older versions are reached via `t_ctid` chain. Index scans return ctid of latest version, then visibility check follows chain if needed.

## 4. Garbage Collection: Vacuum and Purge

Old versions accumulate until no active transaction can see them. Reclamation:

### 4.1 PostgreSQL VACUUM

- **VACUUM**: marks dead tuples (xmax committed and no active snapshot can see them) as reusable space within the page; doesn't return space to OS.
- **VACUUM FULL**: rewrites table, returns space to OS; takes exclusive lock.
- **Autovacuum**: background workers triggered by `autovacuum_vacuum_threshold` (default 50) + `autovacuum_vacuum_scale_factor` (default 0.2 = 20% of table).
- **VACUUM FREEZE**: marks tuples as frozen (xid = FrozenTransactionId) to prevent transaction ID wraparound.

**Bloat**: if vacuum can't keep up (high update rate, long transactions pinning snapshots), table and index bloat grow, hurting performance.

### 4.2 InnoDB Purge

- **Purge thread**: removes undo records when no read view needs them.
- **History list**: undo records waiting for purge; `INNODB_TRX` and `INNODB_TRX_ROLLBACK_SEGMENT` monitor.
- **Long transactions**: prevent purge, causing undo log growth and potential `ERROR 1205 Lock wait timeout` or history list overflow.

### 4.3 Oracle Purge

- **Automatic Undo Management (AUM)**: undo retention period; `ORA-01555` if exceeded.
- **Flashback Query**: `AS OF SCN/TIMESTAMP` uses undo to reconstruct historical states.

## 5. MVCC and Indexes

Indexes complicate MVCC:

- **PostgreSQL**: index entries point to ctid of latest version. When a tuple is updated, new index entries are added for indexed columns; old entries remain until vacuum removes them. This causes **index bloat** on update-heavy tables.
- **HOT updates**: if updated columns aren't indexed, new version on same page; index entries unchanged (ctid points to page, not slot). HOT updates avoid index bloat and are faster.
- **InnoDB**: secondary indexes store primary key value, not ctid; updates to non-indexed columns don't touch secondary indexes.
- **Index-only scans**: PostgreSQL can use index-only scans if visibility map shows all tuples on page are visible to all transactions—requires vacuum to set bits.

## 6. Anomalies and Limitations

MVCC doesn't eliminate all anomalies:

- **Write skew**: two transactions read same snapshot, write different rows, violate constraint. SI allows this; SSI detects and aborts.
- **Serialization failures**: even with SSI, high contention causes aborts; applications must retry.
- **Long transactions**: pin old versions, prevent vacuum, cause bloat and `snapshot too old` errors.
- **Write amplification**: each update writes full tuple version + WAL; HOT updates reduce this.
- **Space overhead**: multiple versions coexist; tables can be 2–10× larger than logical data under heavy update load.

## 7. Practical Tuning

### PostgreSQL

```sql
-- Tune autovacuum for update-heavy tables
ALTER TABLE hot_table SET (
  autovacuum_vacuum_scale_factor = 0.05,  -- vacuum at 5% dead tuples
  autovacuum_vacuum_threshold = 1000,
  autovacuum_analyze_scale_factor = 0.02
);

-- Check bloat
SELECT schemaname, tablename, n_dead_tup, n_live_tup,
       round(100.0*n_dead_tup/(n_live_tup+n_dead_tup),2) AS dead_pct
FROM pg_stat_user_tables
ORDER BY n_dead_tup DESC;

-- Find long-running transactions blocking vacuum
SELECT pid, now() - xact_start AS duration, query
FROM pg_stat_activity
WHERE xact_start IS NOT NULL
ORDER BY xact_start;
```

### MySQL/InnoDB

```sql
-- Monitor purge lag
SELECT * FROM information_schema.innodb_trx;
SELECT * FROM information_schema.innodb_metrics WHERE name LIKE '%purge%';

-- Tune purge
SET GLOBAL innodb_purge_threads = 4;
SET GLOBAL innodb_purge_batch_size = 500;
```

## 8. MVCC vs Locking: When to Choose

| Factor | MVCC | Locking |
|---|---|---|
| Read concurrency | Excellent (no blocking) | Poor (readers block writers) |
| Write concurrency | Good (row-level) | Depends on granularity |
| Complexity | High (versions, vacuum) | Lower |
| Anomalies | SI anomalies (write skew) | Depends on isolation level |
| Space overhead | High (versions) | Low |
| Long transactions | Problematic (pin versions) | Problematic (hold locks) |

Modern OLTP systems overwhelmingly choose MVCC: PostgreSQL, MySQL/InnoDB, Oracle, SQL Server (with RCSI), MongoDB (WiredTiger), CockroachDB, TiDB. Locking survives in niche cases: serializable isolation in some systems, explicit `SELECT FOR UPDATE` for critical sections, and distributed systems needing strong consistency.

## 9. Visibility Rules Walkthrough

PostgreSQL's tuple header carries `t_xmin` (inserting transaction ID) and `t_xmax` (deleting/locking transaction ID), plus a command ID (`cmin`/`cmax`) for intra-transaction ordering. A tuple version is visible to transaction T with snapshot `(xmin_snapshot, xmax_snapshot)` iff:

1. `t_xmin < T.xmin` and `t_xmin` was committed before T's snapshot (or `t_xmin = T.xmin` for own writes), AND
2. `t_xmax` is 0 (never deleted) OR `t_xmax >= T.xmax` OR `t_xmax` is still in-progress/uncommitted.

Walk through three versions of one row:

```
v1: xmin=100, xmax=200   (inserted by T100, deleted by T200)
v2: xmin=200, xmax=350   (updated by T200, deleted by T350)
v3: xmin=350, xmax=0     (current version, inserted by T350)
```

- A reader with snapshot taken at time when committed XIDs were {…,99,150,250,400} sees: v1 invisible (xmin=100 committed but xmax=200 also committed → deleted), v2 invisible (xmax=350 committed → deleted), v3 visible. Result: the current row.
- A reader whose snapshot includes T200 committed but not T350 sees v2 only.
- A reader whose snapshot predates T200 sees v1 only.

This is why MVCC gives each transaction a *consistent snapshot* — the database appears frozen at snapshot time. The cost: old versions persist until no snapshot can still see them.

**Index interaction.** PostgreSQL indexes store *all* tuple versions' keys (an update to an indexed column inserts a new index entry pointing to the new version). Index-only scans use the visibility map to skip heap fetches for pages known all-visible; heavy update churn degrades this until vacuum sets bits.

## 10. Vacuum, Bloat, and the Operational Tax

Autovacuum is PostgreSQL's garbage collector. It scans for dead tuples (xmax committed and no snapshot needs them) and marks space reusable. Failure modes:

- **Table bloat**: pages with scattered live tuples can't be returned to the OS; `pgstattuple` shows `free_percent`. Fix: `VACUUM FULL`/`pg_repack` (rewrites table), or preventive `fillfactor` tuning.
- **Index bloat**: dead index entries accumulate; `REINDEX` rebuilds. `hypopg`/`pg_stat_statements` help find bloated indexes via `pg_relation_size` vs live-tuple estimates.
- **Wraparound**: PostgreSQL's 32-bit XID space forces a vacuum freeze every ~2 billion transactions to prevent XID wraparound corruption. `autovacuum_freeze_max_age` triggers aggressive vacuums; ignoring it risks `database is not accepting commands` shutdown.
- **Long transactions pin snapshots**: a forgotten `BEGIN; SELECT ...` on a reporting replica can hold back vacuum for days, ballooning the primary. `pg_stat_activity.backend_xmin` reveals the oldest snapshot; `idle_in_transaction_session_timeout` kills offenders.

MySQL InnoDB's undo log plays the analogous role: purge thread removes undo records no read view needs. Oracle uses SCN-based undo segments. The pattern is identical—**snapshot isolation requires garbage collection proportional to snapshot lifetime × write rate**.

## 11. Exercises

1. **Visibility trace.** Given version chains for a row updated by T1(insert),T2,T3,T4 with commit order T1,T3,T2,T4, determine which version a snapshot at each commit boundary sees. Explain why commit *order* matters, not transaction ID order.

2. **Bloat diagnosis.** A table shows `n_dead_tup=5M`, `n_live_tup=1M`, `last_autovacuum` 3 days ago. Diagnose three possible causes and the fix for each.

3. **SSI vs SI decision.** A banking app transfers between accounts. Under SI, two concurrent transfers can both pass balance checks and commit, violating the sum invariant. Show the interleaving and explain how SSI's predicate-lock tracking detects it.

4. **Wraparound prevention.** Estimate how long until XID wraparound for a system doing 10K commits/sec. What monitoring would you add?

5. **HOT update trade-off.** PostgreSQL's HOT update avoids index maintenance when indexed columns aren't touched. Quantify the benefit (index size, write amplification) and the cost (page space pressure, earlier vacuum need).

## 12. Summary

MVCC is the enabling technology for modern OLTP: it provides non-blocking reads, snapshot isolation, and the foundation for serializable snapshot isolation. Its costs—version storage, vacuum pressure, index bloat—are manageable with proper tuning but require operational discipline. Understanding MVCC internals (version chains, visibility rules, vacuum) is essential for diagnosing production issues: table bloat, `snapshot too old` errors, serialization failures, and unexpected query slowdowns after heavy updates.

## 13. The Snapshot Structure in Detail

PostgreSQL's snapshot is a triple $(xmin, xmax, xip_{list})$ captured at transaction start (or first statement under READ COMMITTED):

- **xmin**: the lowest transaction ID still in progress at snapshot time. Any version with $t\_xmax < xmin$ is definitely dead to all future snapshots (its deleter committed before the snapshot horizon).
- **xmax$: one past the highest transaction ID assigned at snapshot time. Versions with $t\_xmin \ge xmax$ were inserted after the snapshot—strictly invisible.
- **xip_list**: the list of transaction IDs in progress at snapshot time. A version whose $t\_xmin$ or $t\_xmax$ appears in this list has an *unknown* commit status—the snapshot conservatively treats it as not-yet-committed.

The full visibility predicate for a version $v$ at snapshot $S$:

$$
\text{visible}(v, S) \iff
\begin{cases}
v.t\_xmin \in S.xip_{list} & \text{invisible (uncommitted inserter)} \\
v.t\_xmin \ge S.xmax & \text{invisible (inserted after snapshot)} \\
v.t\_xmin < S.xmax \land v.t\_xmin \text{ committed} & \text{candidate} \\
\text{AND } (v.t\_xmax = 0 \lor v.t\_xmax \in S.xip_{list} \lor v.t\_xmax \ge S.xmax)
\end{cases}
$$

The last clause is subtle: a version is deleted-for-us only if its deleter $t\_xmax$ is *committed* and its commit precedes our snapshot horizon. If $t\_xmax$ is in $xip_{list}$ (deleter still running) or $\ge xmax$ (deleter started after snapshot), the version is still visible—we see the row as it was before the pending delete.

**Command IDs (cmin/cmax)** handle intra-transaction ordering: within one transaction, a row inserted and then deleted must be invisible to the transaction's own later reads, which pure XID comparison can't express (same xmin for both versions). cmin/cmax order operations within a transaction.

## 14. InnoDB Read Views and the Purge Thread

MySQL/InnoDB's MVCC differs structurally: the clustered index holds only the *latest* version of each row; history lives in the **undo log** as before-images chained by `DB_TRX_ID` and `DB_ROLL_PTR`.

A **read view** is InnoDB's snapshot: `(low_limit_id, up_limit_id, trx_ids[])` where `low_limit_id` is the smallest active trx id, `up_limit_id` the next-to-be-assigned, and `trx_ids` the set of active transactions. Visibility for a row version with transaction id `trx_id`:

- `trx_id < low_limit_id` → visible (committed before the view).
- `trx_id >= up_limit_id` → invisible (started after the view).
- `trx_id ∈ trx_ids` → invisible (still active at view creation).
- Otherwise → the version's commit status must be checked in the transaction system's commit list.

If the latest version is invisible, InnoDB walks the undo chain (`DB_ROLL_PTR`) applying before-images until it finds a visible version—this is why long undo chains degrade read latency: each step is a random page access into the undo tablespace.

**Purge** is InnoDB's vacuum: a dedicated thread (configurable via `innodb_purge_threads`, default 4 in modern versions) removes undo records that no read view can still need. The **history list** (`INNODB_METRICS` / `information_schema.innodb_trx`) tracks pending purge work. If a long-running transaction pins an old read view, purge stalls, the history list grows, and eventually you hit `ERROR 1205` lock-wait timeouts or history-list-length limits—the InnoDB analog of PostgreSQL's `snapshot too old`.

## 15. MVCC in Distributed SQL: Spanner and CockroachDB

Google Spanner and CockroachDB extend MVCC across replicas using a **global timestamp oracle** rather than a local XID counter:

- Every transaction reads at a **timestamp** $ts$ drawn from the oracle (Spanner: TrueTime-bounded; CockroachDB: HLC—hybrid logical clock combining physical time and a logical counter).
- Writes carry the commit timestamp; a write-write conflict on the same key at overlapping timestamps is resolved by **timestamp ordering**: the later commit timestamp wins, the earlier transaction restarts (CockroachDB) or is pushed forward (Spanner's commit-wait).
- Readers never block; writers may restart under contention—CockroachDB's serializable default surfaces this as `40001` retry errors, exactly like PostgreSQL SSI.
- MVCC versions are stored alongside the data (Spanner: per-key version columns; CockroachDB: MVCC-compressed timestamped values) and garbage-collected once no snapshot below a GC horizon can see them.

The distributed twist: the timestamp oracle must be *roughly* synchronized across nodes, and clock uncertainty directly translates into commit latency (Spanner's commit-wait holds a transaction open until TrueTime guarantees no earlier timestamp can appear) or correctness risk (CockroachDB's HLC avoids waiting but pays in restarts). This is why single-node MVCC feels "free" while geo-distributed MVCC has a real latency floor.

## 16. Comparison: Three MVCC Architectures

| Property | PostgreSQL (heap MVCC) | InnoDB (undo MVCC) | CockroachDB/Spanner (distributed MVCC) |
|---|---|---|---|
| Old versions stored | In the heap (tuple chain) | In undo log (before-images) | Inline timestamped values |
| Read cost for old version | Follow ctid chain (heap pages) | Walk undo chain (undo pages) | Seek timestamped versions |
| Write cost | New tuple + WAL; HOT if possible | Update in place + undo record + redo | MVCC write intent + replication |
| Garbage collection | VACUUM (table rewrite for space return) | Purge thread (undo truncation) | GC queue per range/replica |
| Bloat locus | Table + indexes | Undo tablespace + history list | Storage engine MVCC garbage |
| Snapshot source | Local XID + xip_list | Read view (trx id set) | Global timestamp oracle (HLC/TrueTime) |
| Anomaly surface | Write skew under SI; SSI at SERIALIZABLE | Similar SI anomalies; next-key locks at RR | Serializability via timestamp ordering + restarts |

The pattern: **where old versions live determines where bloat shows up**. PostgreSQL bloats the table itself; InnoDB bloats the undo log; distributed systems bloat the storage engine's version store. Operations teams diagnose the same disease—snapshot lifetime × write rate—in three different organs.

## 17. Additional Exercises

6. **Snapshot simulation.** Given xids assigned 1–20 with commits at various points, construct the snapshot triple for a transaction starting after xid 15 commits but while xid 17 is still running. Determine visibility of versions with xmin ∈ {14, 16, 18} and xmax ∈ {0, 15, 19}.

7. **Undo chain cost.** An InnoDB row has been updated 50 times; a read view from 40 updates ago reads it. Count the undo records traversed and estimate the I/O if each undo page is a random read. Propose a mitigation (read view refresh, shorter transactions).

8. **HLC vs TrueTime.** Explain why CockroachDB's HLC can commit without waiting while Spanner's TrueTime must commit-wait. What does each choice cost in latency vs restart rate?

9. **Vacuum starvation.** A reporting query runs `BEGIN; SELECT ...;` (idle in transaction) for 6 hours on a primary with 10K updates/sec. Estimate dead-tuple accumulation and describe the monitoring query that would have caught it earlier.

10. **Design comparison.** Argue for PostgreSQL-style heap MVCC vs InnoDB-style undo MVCC for a workload that is (a) 95% reads of recent data, (b) frequent `SELECT ... AS OF`-style historical reads, (c) heavy update churn. Cite specific costs from the comparison table.
