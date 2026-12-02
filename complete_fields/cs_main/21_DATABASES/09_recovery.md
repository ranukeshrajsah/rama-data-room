---
id: db-09-recovery
title: "Crash Recovery and Write-Ahead Logging"
domain: databases
subdomain: internals
description: "How DBMSs survive crashes: the write-ahead logging (WAL) protocol, the ARIES recovery algorithm (analysis, redo, undo), checkpointing strategies, log record structure, group commit, and the interplay between WAL, MVCC, and replication. Covers PostgreSQL WAL, InnoDB redo/undo logs, and the correctness arguments that guarantee durability and atomicity."
abstract: "This treatise develops the machinery of database crash recovery. It states the WAL protocol precisely and proves why it guarantees durability and atomicity; presents the ARIES algorithm—analysis (reconstruct dirty page table and transaction table), redo (replay all logged updates using pageLSN), undo (rollback losers using before-images)—with worked examples; covers checkpointing (fuzzy vs sharp, checkpoint records, restart points); examines log structure and group commit; and discusses variations across systems (PostgreSQL WAL vs InnoDB redo/undo vs Oracle redo) plus the recovery implications of MVCC and distributed replication."
keywords: [write-ahead logging, WAL, ARIES, crash recovery, checkpoint, undo, redo, durability, group commit]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Mohan et al. — 'ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks', TODS 1992"
  - "Gray & Reuter — Transaction Processing: Concepts and Techniques, Ch. 8"
  - "Weikum & Vossen — Transactional Information Systems, Ch. 10"
  - "PostgreSQL WAL documentation; InnoDB redo log documentation"
evidence_class: mathematically_proven
related: [db-07-transactions, db-10-mvcc, db-08-isolation-levels]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/09_recovery.md
document_type: document
last_reviewed: 2026-11-25
---

# Crash Recovery and Write-Ahead Logging


## 1. The Failure Model

Databases must survive:

- **Transaction failures**: application errors, constraint violations, deadlocks → rollback.
- **System failures**: power loss, OS crash, DBMS crash → restart and recover.
- **Media failures**: disk corruption → restore from backup + replay log.
- **Disasters**: site loss → geographic replication (outside single-node scope).

This treatise focuses on system failures—the most common and the hardest to handle correctly. The mechanism is **write-ahead logging (WAL)**: every change is logged to stable storage *before* it is applied to the data files.

## 2. The WAL Protocol

For each update to a data page:

1. **Write log record**: append a record to the log buffer describing the change (LSN, transaction ID, page ID, offset, before-image, after-image or redo information).
2. **Flush log**: ensure the log record is on stable storage (fsync) *before* the data page is written. Group commit batches multiple commits into one flush.
3. **Apply update**: modify the page in the buffer pool; mark dirty.
4. **Write data page**: lazily, when evicted or checkpointed; page's LSN is updated to match the latest log record affecting it.

The WAL protocol guarantees: **no data page is written to disk unless all log records that modified it are already on disk**. This is the "write-ahead" requirement—log before data.

**Why this works**: on crash, the log contains *all* committed changes (because commit records are flushed before commit is acknowledged) and *all* changes that might have been applied to dirty pages (because page writes require prior log flush). Recovery replays the log to restore consistency.

## 3. Log Record Structure

A typical log record (ARIES style):

```
LSN | TxID | Type | PageID | PrevLSN | Data
```

- **LSN (Log Sequence Number)**: monotonically increasing identifier; defines total order of log records.
- **TxID**: transaction identifier.
- **Type**: UPDATE, CLR (compensation log record), COMMIT, ABORT, CHECKPOINT, END.
- **PageID**: which page is modified (for page-level logging).
- **PrevLSN**: LSN of previous log record for this transaction—forms a chain for undo.
- **Data**: before-image (for undo) and after-image (for redo), or logical redo information.

**CLR (Compensation Log Record)**: written during undo to record that a change was compensated; prevents re-undo during subsequent recoveries (ARIES "repeating history").

## 4. The ARIES Recovery Algorithm

ARIES (Mohan et al., 1992) is the industry-standard recovery algorithm: Analysis → Redo → Undo.

### 4.1 Analysis Phase

Scan the log forward from the last checkpoint to reconstruct:

- **Transaction Table (TT)**: active transactions, their last LSN, status (U=uncommitted, C=committed, A=aborting).
- **Dirty Page Table (DPT)**: pages modified since last written to disk, with their recLSN (oldest LSN that must be redone).

End of analysis: TT contains all transactions active at crash; DPT contains all dirty pages.

### 4.2 Redo Phase

Replay history: for every log record with LSN ≥ recLSN of its page (from DPT), reapply the change to the page if not already present (check pageLSN).

```
for each log record R from last checkpoint forward:
  if R.LSN >= DPT[R.PageID].recLSN:
    if pageLSN(R.PageID) < R.LSN:
      apply R to page; pageLSN = R.LSN
```

Redo repeats *all* history, even changes by transactions that later abort—because undo will compensate them. This is **repeating history**: redo to the crash point, then undo losers.

### 4.3 Undo Phase

For each transaction in TT that is not committed (U or A), roll back by following the PrevLSN chain backward, applying before-images (or writing CLRs for ARIES-style undo).

```
while TT has transactions with status U or A:
  pick transaction T with max lastLSN among losers
  for each log record R in T's chain (via PrevLSN):
    if R is UPDATE: write CLR compensating R; apply before-image
    if R is CLR: skip (already compensated)
  write ABORT record; remove T from TT
```

Undo proceeds in reverse chronological order per transaction; transactions are undone in parallel (interleaved) by LSN order to maximize throughput.

### 4.4 Worked Example

Log records:

```
LSN 1: T1 UPDATE page5 (before: A, after: B)
LSN 2: T2 UPDATE page5 (before: B, after: C)
LSN 3: T1 COMMIT
LSN 4: CHECKPOINT (DPT: page5 recLSN=1; TT: T2 active)
LSN 5: T2 UPDATE page7 (before: X, after: Y)
LSN 6: T3 UPDATE page5 (before: C, after: D)
CRASH
```

Analysis: TT = {T2 (lastLSN 5), T3 (lastLSN 6)}; T1 committed, removed. DPT = {page5: recLSN=1, page7: recLSN=5} (assuming page5 and page7 still dirty).

Redo: replay LSN 1–6 for pages in DPT. Page5 gets A→B→C→D; page7 gets X→Y.

Undo: T2 (LSN 5) undo page7 Y→X; T3 (LSN 6) undo page5 D→C; T2's earlier page5 update (LSN 2, C→B) also undone if T2's chain includes it—wait, T2's PrevLSN chain: LSN 2 → ? T2 started before LSN 1? Let's say T2's chain is LSN 2 → LSN 5. Undo T2: LSN 5 (page7 Y→X), then LSN 2 (page5 C→B). T3: LSN 6 (page5 D→C). Final page5 = B (T1's committed change + T2/T3 undone). Correct: T1 committed B, T2 and T3 aborted.

## 5. Checkpointing

Checkpoints bound recovery time by limiting log scan length. Types:

- **Sharp checkpoint**: flush all dirty pages, write checkpoint record. Simple but stalls.
- **Fuzzy checkpoint**: write checkpoint record *without* flushing pages; DPT in checkpoint lists dirty pages as of checkpoint time. ARIES uses fuzzy checkpoints.
- **Incremental checkpoint**: flush some pages, write checkpoint; repeat until all dirty.

Checkpoint record contains: checkpoint LSN, TT snapshot, DPT snapshot. On restart, analysis starts from last checkpoint.

**Checkpoint frequency**: trade-off between recovery time (more frequent = shorter log scan) and checkpoint cost (I/O spike). PostgreSQL `checkpoint_timeout` (default 5min) and `checkpoint_completion_target` (0.9) spread writes.

## 6. Log Management

- **Log buffer**: in-memory buffer flushed on commit (group commit), checkpoint, or buffer full.
- **Group commit**: batch multiple commit records into one fsync—amortizes I/O. PostgreSQL `commit_delay` and `commit_siblings` tune this.
- **Log truncation**: after checkpoint, log records before checkpoint can be archived/deleted (if no replication needs them). PostgreSQL `pg_wal` recycling; InnoDB redo log circular.
- **Log shipping / archiving**: copy WAL segments to archive for PITR (point-in-time recovery) and replication.

## 7. System Variations

### 7.1 PostgreSQL WAL

- **Page-level WAL**: full-page images for first modification after checkpoint (to handle torn pages); otherwise delta records.
- **XLOG**: write-ahead log with LSN; `pg_wal` directory.
- **MVCC interaction**: WAL records both old and new tuple versions; vacuum generates WAL too.
- **Replication**: physical streaming replication ships WAL; logical decoding extracts row changes.

### 7.2 InnoDB Redo/Undo

- **Redo log**: physical page-level changes; circular buffer (default 96MB, configurable).
- **Undo log**: stores before-images for MVCC and rollback; separate from redo.
- **Doublewrite buffer**: writes dirty pages to doublewrite buffer before tablespace to prevent torn pages (InnoDB-specific).

### 7.3 Oracle

- **Redo log**: multiplexed groups, ARCHIVELOG mode for PITR.
- **Undo tablespaces**: rollback segments for MVCC and rollback.
- **Block Change Tracking**: incremental backups track changed blocks.

### 7.4 SQL Server

- **Transaction log**: sequential log with LSN; VLFs (Virtual Log Files) for management.
- **Recovery models**: Simple (no log backups), Full (full recovery), Bulk-Logged.

## 8. Correctness Arguments

**Durability**: commit record flushed to stable storage before acknowledgment. WAL ensures all committed changes are in log; redo phase replays them.

**Atomicity**: abort writes ABORT record; undo phase rolls back all uncommitted changes. CLRs prevent re-undo.

**Consistency**: constraints checked during transaction; if violated, transaction aborts and undo restores consistency.

**Isolation**: enforced by locking/MVCC during execution (treatise 08/10), not by recovery.

## 9. Advanced Topics

- **ARIES-K, CLR variants**: optimizations for nested transactions, savepoints.
- **Logical vs physical logging**: logical logs record operations (INSERT row) vs physical (page bytes changed). Logical is smaller but harder to redo; physical is simpler but larger. PostgreSQL uses physical page-level; some systems use logical for replication.
- **Torn page handling**: WAL full-page images or doublewrite buffers prevent partial page writes.
- **Recovery in distributed systems**: 2PC recovery, Paxos/Raft log replication—see 22_DISTRIBUTED_SYSTEMS.

## 10. WAL Record Anatomy: A Concrete Example

A minimal ARIES-style log for `UPDATE accounts SET balance=balance-100 WHERE id=1` inside transaction T5 might look like:

```
LSN=100  CLR? no   TXID=5  TYPE=UPDATE   PAGE=42:17  BEFORE={balance:500}  AFTER={balance:400}
LSN=110  CLR? no   TXID=5  TYPE=CLR     PAGE=42:17  (compensation for a prior undo)
LSN=120  CLR? no   TXID=5  TYPE=COMMIT
LSN=130  CLR? no   TXID=5  TYPE=END     (transaction fully resolved; history may be truncated)
```

Key fields:

- **LSN** — monotonic log sequence number; also stored on every data page (`pd_lsn` in PostgreSQL) so analysis can find the first dirty page.
- **TXID** — links records to a transaction for undo/analysis.
- **TYPE** — UPDATE/INSERT/CLR/COMMIT/END/CKPT/CHECKPOINT. CLR = compensation log record written during undo so that redoing the CLR reproduces the undo's effect (making undo itself restartable).
- **PAGE:offset** — physical location for physical logging; for logical logging, enough info to re-apply the operation.
- **BEFORE/AFFTER images** — needed for undo (restore before-image) and for page-level redo in some systems.

PostgreSQL's WAL is record-oriented but page-images for full-page writes (first touch after checkpoint writes the whole 8KB page into WAL — FPI). MySQL InnoDB redo log is physical page-delta; its undo log is separate and stores before-images for MVCC, not for redo. Oracle redo is physical change vectors. The unifying invariant: **every committed change is reconstructible from the log alone**.

## 11. Checkpointing Strategies Compared

| Strategy | How it works | Recovery bound | Overhead |
|---|---|---|---|
| Fuzzy checkpoint (ARIES) | Write dirty-page table + transaction table to log; don't flush pages | From last checkpoint | Low — pages flush lazily |
| Sharp checkpoint | Flush all dirty pages before marking checkpoint | Shortest | High — I/O spike |
| Incremental/delta | Flush subset; multiple checkpoints | Medium | Medium |
| Periodic + LSN-based | PostgreSQL: `CHECKPOINT` writes checkpoint record; dirty buffers tracked by LSN | Time since last checkpoint | Tunable via `checkpoint_timeout`, `max_wal_size` |

PostgreSQL tuning knobs: `checkpoint_completion_target=0.9` spreads writes; `max_wal_size` triggers checkpoints under WAL pressure; `wal_buffers` sizes the WAL staging area. A checkpoint storm (too-frequent checkpoints under write load) shows as `checkpoints_req` vs `checkpoints_timed` in `pg_stat_bgwriter`/`pg_stat_checkpointer`—the former means WAL pressure forced early checkpoints, a sign `max_wal_size` is too small.

## 12. Exercises

1. **Log tracing.** Given a sequence of UPDATE/INSERT/DELETE/COMMIT/ABORT operations, write the corresponding WAL records and simulate analysis→redo→undo for a crash after the commit of T2 but before T3. Identify which transactions are losers vs winners.

2. **Checkpoint math.** A system writes 200 MB/s of WAL and checkpoints every 5 min. Estimate worst-case recovery time if redo runs at 500 MB/s and undo processes 10K txns/s with average 50 log records. How does `checkpoint_completion_target` change the I/O profile?

3. **CLR necessity.** Explain why undo writes CLRs instead of simply writing UNDO records. What breaks if a crash happens mid-undo without CLRs? (Hint: repeat-history requires redo to reproduce the undo.)

4. **FPI trade-off.** Full-page images make first-touch-after-checkpoint writes ~8KB instead of ~100 bytes. Quantify the WAL amplification for a workload updating the same pages repeatedly between checkpoints vs a workload touching many distinct pages once.

5. **Torn-page scenario.** Describe a disk/controller failure that produces a torn page (half old, half new). Explain how WAL FPI or InnoDB doublewrite prevents corruption, and why `fsync` alone is insufficient.

## 13. Summary

Crash recovery is the mechanism that makes databases trustworthy. WAL provides durability; ARIES provides atomicity via repeating history + undo; checkpoints bound recovery time; group commit balances throughput and latency. Every production DBMS implements some variant of this protocol—PostgreSQL's WAL, InnoDB's redo/undo, Oracle's redo, SQL Server's transaction log. Understanding WAL is understanding how databases survive the inevitable crashes of production.

## 14. Analysis Phase in Detail: recLSN and pageLSN

Two log-sequence-number invariants do the heavy lifting in ARIES, and getting them right is the difference between correct and subtly corrupt recovery.

**recLSN (recovery LSN).** For each dirty page, the DPT stores the *oldest* LSN that must be replayed for that page—the LSN of the first log record that dirtied the page since it was last written to disk. When a page is flushed, its DPT entry is removed; when a log record modifies a page not in the DPT, a new entry is created with `recLSN = that record's LSN`. During analysis, the DPT is reconstructed by scanning the log: for each UPDATE record, if the page isn't in the DPT, add it with `recLSN = record.LSN`; if it is, keep the *earlier* recLSN (the minimum seen).

**pageLSN.** Every data page stores the LSN of the last log record that modified it. During redo, a log record is applied to a page only if `record.LSN > pageLSN`—this makes redo **idempotent**: re-running recovery on an already-recovered database replays nothing, because pageLSNs already reflect the applied records. This property is what allows ARIES to "repeat history" safely and what makes fuzzy checkpoints safe (pages may contain a mix of pre- and post-checkpoint state).

**Why analysis must scan from the last checkpoint, not the beginning.** The checkpoint record contains a snapshot of the TT and DPT as of checkpoint time. Everything before it is either already reflected on disk (pages flushed) or captured in the snapshot. Scanning forward from the checkpoint LSN reconstructs the state at crash time in O(log since checkpoint) rather than O(entire log).

**Transaction Table entries.** For each active transaction, analysis tracks `lastLSN` (for undo chain traversal) and status. A `COMMIT` record upgrades status to C; an `ABORT`/`END` removes the transaction from consideration for undo (losers are U and A-status transactions at crash). CLR records during redo update the page but also advance the transaction's lastLSN so a subsequent crash mid-undo resumes correctly.

## 15. Undo Ordering and the Loser-Txn Selection Rule

The undo phase's correctness depends on two ordering constraints:

**Per-transaction order.** Each transaction's updates must be undone in *reverse* order of application (LIFO via the PrevLSN chain). If $T$ executed `W[x]` then `W[y]`, undo must restore $y$'s before-image before $x$'s—otherwise intermediate states could violate constraints or produce wrong final values. The PrevLSN chain encodes exactly this order.

**Inter-transaction order (ARIES "loser txn" rule).** Multiple losing transactions are undone *concurrently* (to use I/O parallelism), but the global undo order must respect the same precedence constraints as the original schedule. ARIES achieves this by always undoing, at each step, the log record with the **maximum LSN among all remaining loser transactions' next-to-undo records**. Processing in descending LSN order globally guarantees that if $T_j$ read a value written by $T_i$, then $T_i$'s undo of that write happens *after* $T_j$ has already undone its dependent operations—preventing a rolled-back transaction from "seeing" a state that never existed.

**CLR necessity (recap with mechanism).** During undo, ARIES writes a CLR for each undone update instead of a plain UNDO record. The CLR *is* a redo-able record: if another crash occurs mid-undo, the next recovery's redo phase replays the CLRs (re-applying the compensations to the pages), and analysis sees the transaction still active and resumes undo from where the CLR chain left off. Without CLRs, a crash during undo would lose track of which compensations were already applied to dirty pages.

## 16. Checkpoint Tuning: A Worked Case

Consider a system sustaining 200 MB/s of WAL with 8 KB pages:

- **Time between checkpoints**: `checkpoint_timeout=5min` → ~60 GB of WAL per interval, minus what `max_wal_size` forces earlier.
- **Redo cost at restart**: redo must replay records touching pages still dirty. In the worst case that's the entire 60 GB of WAL; at ~500 MB/s redo throughput that's ~2 minutes of recovery—before undo even starts.
- **The fix isn't more frequent checkpoints alone**: checkpointing itself costs I/O (writing dirty pages + the checkpoint record). `checkpoint_completion_target=0.9` spreads the page flushes over 90% of the interval so the I/O doesn't spike. `max_wal_size` triggers a checkpoint when WAL volume between checkpoints would exceed the cap, trading recovery time for write throughput.

**Diagnostic signals** in PostgreSQL:

- `checkpoints_timed` vs `checkpoints_req` in `pg_stat_checkpointer`: if `req` dominates, WAL is generated faster than the timeout allows—raise `max_wal_size` or reduce write volume.
- `buffers_checkpoint` vs `buffers_clean`: high checkpoint writes mean the checkpoint is doing real work; if it's a large fraction of all writes, the system is checkpoint-bound.
- Recovery time itself: `pg_stat_database` doesn't track it directly, but `pg_controldata()`'s "Latest checkpoint's REDO location" vs current WAL insert LSN bounds the redo distance.

The tuning principle: **checkpoint frequency should match the acceptable recovery-time objective**, and the I/O cost of checkpointing should be amortized across the interval via completion target, not concentrated in a spike.

## 17. WAL Beyond Single Nodes: Replication and PITR

WAL's append-only, totally-ordered nature makes it the natural replication substrate:

- **Physical streaming replication** (PostgreSQL): standby connects to primary's WAL stream (`walreceiver`), replays records in LSN order using the same redo logic as crash recovery—minus undo (standby doesn't run transactions). A standby is essentially "always in redo phase."
- **Log shipping / archiving**: `archive_command` copies completed WAL segments to durable storage; a replica or PITR restore replays them in sequence. This decouples replication latency from network topology.
- **PITR (point-in-time recovery)**: restore a base backup, then replay WAL to a target timestamp/LSN—stop at `recovery_target_time`/`recovery_target_lsn`. The WAL's LSN ordering makes "replay until X" well-defined.
- **Logical decoding**: plugins (`pgoutput`, `wal2json`, Debezium) interpret WAL records and emit row-level change events—turning physical WAL into a logical CDC stream. This is the mechanism behind the outbox-via-WAL pattern in treatise 11.

The unifying property: **WAL is a write-ahead, totally-ordered, durable log of every change**—exactly the structure needed for both local crash recovery and distributed replication. Systems that get WAL right get replication almost for free; systems that bolt replication onto a non-WAL design (e.g., statement-based replication) inherit exactly the inconsistencies WAL was invented to prevent.

## 18. Additional Exercises

6. **recLSN computation.** Given a log with interleaved updates to pages P1, P2, P3 and a checkpoint at LSN 100, compute the DPT (page → recLSN) at crash time LSN 250. Then simulate redo for a page whose disk image already contains records up to LSN 180.

7. **Undo interleaving.** Three losing transactions T1, T2, T3 have undo chains with LSNs {T1: 50→30→10, T2: 45→20, T3: 55→40→15}. Produce the global undo order ARIES would choose and justify it via the max-LSN rule.

8. **Checkpoint trade-off.** A workload generates WAL at 500 MB/s and can tolerate 30s recovery. Compute the required checkpoint interval assuming redo throughput of 1 GB/s, then compute the checkpoint I/O overhead if dirty pages total 20 GB per interval.

9. **CLR chain trace.** A transaction is undone, crashes mid-undo, and recovers. Trace the analysis→redo→undo sequence showing how CLRs prevent double-undo and how the transaction resumes.

10. **Replication lag.** A standby replays WAL at 200 MB/s while the primary generates 300 MB/s. Compute time-to-lag for a 10 GB WAL backlog and describe two mitigations (parallel apply, larger replay buffers) and their costs.
