---
id: db-06-storage-engines
title: "Storage Engines: Pages, Records, Buffering, and Column Stores"
domain: databases
subdomain: internals
description: "The physical layer of a DBMS: how data is laid out on disk and in memory. Covers page-based storage, heap file organization, slotted pages, record layout and alignment, buffer pool management and replacement policies, the B-tree vs LSM-tree architectural divide, compression techniques, and columnar storage formats (row vs column orientation) that power analytics."
abstract: "This treatise examines how database systems physically store and access data. It covers disk fundamentals relevant to DB design (seeks, rotational latency, page size), heap file organization and slotted-page record management, buffer pool architecture and eviction policies (LRU, clock, ARC, LRU-K), the two dominant storage engine architectures—update-in-place B-tree engines (InnoDB, Postgres heap) and append-only LSM-tree engines (RocksDB, Cassandra)—comparing their write amplification, read performance, and space efficiency. It then develops columnar storage: why column orientation wins for analytics, major formats (Parquet, ORC, Arrow), compression codecs, and the hybrid row/column designs (hybrid tables, HTAP) that blur the boundary."
keywords: [storage engine, buffer pool, B-tree, LSM-tree, columnar storage, Parquet, compression, page, heap file]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Ramakrishnan & Gehrke — Database Management Systems (3rd ed.), Ch. 8–9"
  - "Graefe — 'Query Evaluation Techniques for Large Databases', ACM TODS 1993"
  - "Stonebraker et al. — 'C-Store: A Column-oriented DBMS', VLDB 2005"
  - "Apache Parquet and ORC file format specifications"
evidence_class: widely_accepted_practice
related: [db-05-indexing, db-07-transactions, db-13-olap-stores]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/06_storage_engines.md
document_type: document
last_reviewed: 2026-11-25
---

# Storage Engines: Pages, Records, Buffering, and Column Stores






## 1. Disk and the Case for Buffering

Databases are I/O bound. A modern NVMe SSD delivers ~500K–1M random 4KB IOPS; a spinning HDD ~100–200. RAM delivers ~10ns latency vs ~100μs for SSD. The buffer pool exploits this gap: cache frequently accessed pages in memory so most accesses never reach disk.

The unit of I/O is the **page** (typically 8KB in PostgreSQL, 16KB in MySQL/InnoDB, configurable). Pages are read/written atomically by the storage layer; the DBMS manages their lifecycle in memory.

## 2. Heap File Organization

The **heap** is where tuple data lives. Organization options:

- **Slotted pages**: each page has a header (page id, free space pointer, tuple count) and a slot directory of (offset, length) pairs pointing to records stored from the end backward. Records can move within a page on update without changing external pointers (TID = page# + slot#). Used by PostgreSQL, SQL Server, SQLite.
- **Paged heap**: fixed-size records at fixed offsets—simpler but wastes space on variable-length data.
- **Heap files with free space map**: PostgreSQL's FSM tracks pages with free space; inserts target pages with room, reducing page splits.

Record layout considerations:
- **Alignment**: fixed-width fields aligned to natural boundaries (4-byte int at 4-byte offset) avoid unaligned access penalties; variable-length data (VARCHAR, TEXT, JSON) stored separately or inline with overflow pointers.
- **TOAST** (PostgreSQL): large values (>2KB) compressed and/or moved to out-of-line storage, keeping the main tuple small and index-friendly.
- **NULL bitmap**: compact bit vector marking null attributes—saves space vs storing explicit null markers.

## 3. Buffer Pool Management

The buffer pool is a large array of page frames in memory. Each frame holds one disk page plus metadata (dirty bit, pin count, LRU position).

### 3.1 Operations

- **Fix/pin**: mark page as in-use (prevent eviction while accessed).
- **Unpin**: release after use.
- **Dirty write**: when a modified page is evicted or checkpointed, write to disk.
- **Read**: if page in pool, return; else read from disk into free frame.
- **Flush**: write dirty pages to disk (checkpoint or eviction).

### 3.2 Replacement policies

- **LRU (Least Recently Used)**: evict oldest-accessed page. Simple; suffers from **sequential scan pollution**—a full table scan evicts the entire hot working set.
- **LRU-K**: evict page whose K-th most recent access is oldest—resists scan pollution by requiring K accesses to stay.
- **ARC (Adaptive Replacement Cache)**: balances recency vs frequency with two LRU lists; self-tuning. Used in some IBM DB2 configurations and PostgreSQL extensions.
- **Clock/second-chance**: circular buffer with reference bits—cheaper than LRU (no list maintenance), approximate LRU.
- **2Q, LRFU**: other approximations.

PostgreSQL uses a clock-sweep variant (`pg_buffercache` shows usage); MySQL/InnoDB uses LRU with midpoint insertion (new pages inserted at midpoint, promoted to head on second access—protects hot set from scans).

### 3.3 Prefetching and readahead

Sequential access patterns trigger readahead: the OS or DBMS reads ahead multiple pages. PostgreSQL's `effective_io_concurrency` and `random_page_cost` interact with this; SSDs have made readahead less critical but still help.

## 4. The B-Tree vs LSM-Tree Divide

This is the deepest architectural choice in storage engines.

### 4.1 B-tree / update-in-place engines

Examples: PostgreSQL heap + B-tree indexes, MySQL/InnoDB, Oracle, SQL Server, SQLite.

- Updates modify pages in place; indexes are separate B-trees pointing to heap TIDs.
- Write cost: one page write per modified index + heap update; WAL records the change.
- Read cost: $O(\log n)$ per lookup; range scans efficient via leaf links.
- Space: pages are ~70% full after random inserts (split overhead); updates can fragment.
- Concurrency: latches/locks on pages; MVCC on heap tuples (PostgreSQL) or undo logs (InnoDB).

### 4.2 LSM-tree / append-only engines

Examples: RocksDB, Cassandra, LevelDB, HBase, ScyllaDB, WiredTiger (optional block-based).

- All writes go to an in-memory **memtable** (sorted structure, often skiplist), then flushed to disk as immutable sorted **SSTables** (Sorted String Tables).
- Multiple SSTable levels ($L_0, L_1, ..., L_k$); background **compaction** merges runs, discarding overwritten/deleted entries (tombstones).
- Point lookups check memtable + Bloom filters on each level's SSTables—$O(\log n)$ per level but levels are few.
- Range scans merge sorted runs.

**Write amplification**: each byte written may be rewritten $O(\log_T N)$ times during compaction (T = fanout). For size-tiered compaction (Cassandra default), WA is higher; leveled compaction (RocksDB default, ScyllaDB) has lower WA but more I/O during compaction.

**Read amplification**: point lookups may check multiple SSTables; Bloom filters mitigate. Range queries merge runs—more CPU but no extra I/O if runs are on disk.

**Space amplification**: during compaction, old and new versions coexist; SA can be 1.2–2× for leveled, higher for size-tiered.

Trade-off summary:

| Property | B-tree | LSM-tree |
|---|---|---|
| Write throughput | Moderate (page splits, random I/O) | High (sequential writes) |
| Read latency (point) | Low ($O(\log n)$) | Slightly higher (multi-level check) |
| Range scan | Fast (leaf links) | Good (merge) |
| Space efficiency | ~70% fill | Higher after compaction |
| Update cost | In-place | Rewrite + compaction |
| Compression | Per-page | Per-SSTable (better) |
| Concurrency | Page latches | Memtable lock + immutable SSTables |

### 4.3 When to choose which

- **OLTP with balanced read/write**: B-tree (PostgreSQL, MySQL) is proven.
- **Write-heavy, append-mostly, time-series, logging**: LSM-tree excels (Cassandra, RocksDB, InfluxDB).
- **Read-heavy with rare updates**: B-tree.
- **Hybrid**: some systems offer both (RocksDB supports both; WiredTiger offers B-tree and LSM modes; TiKV uses RocksDB LSM).

## 5. Columnar Storage

Row-oriented storage writes all attributes of a tuple together—optimal for OLTP where you fetch whole rows. Columnar storage writes all values of a column together—optimal for OLAP where you scan few columns over many rows.

### 5.1 Why columnar wins for analytics

- **I/O reduction**: query `SELECT SUM(price) FROM sales` reads only the `price` column—if 10% of row width, reads 10% of data.
- **Compression**: column values are homogeneous and often low-cardinality or sorted—RLE, dictionary, delta encoding achieve 5–20× compression vs row stores.
- **Vectorization**: columnar batches align with SIMD instructions; modern CPUs process 8–16 values per instruction.
- **Late materialization**: filter on one column, only fetch needed columns for surviving rows.

### 5.2 Formats

- **Apache Parquet**: columnar, nested data support (Dremel encoding for repetition/definition levels), predicate pushdown via statistics (min/max, null count), dictionary encoding, Snappy/Zstd compression. Ubiquitous in data lakes.
- **Apache ORC**: Hive-originated; similar columnar but with stripe-level indexes and ACID support (Hive ACID tables). Better for Hive/Spark ecosystems.
- **Apache Arrow**: in-memory columnar format for zero-copy interchange between systems (Pandas, Spark, DuckDB, Polars). Not a disk format—it's the exchange format.
- **Delta Lake / Iceberg / Hudi**: table formats layering ACID transactions, schema evolution, and time travel on top of Parquet files.

### 5.3 Columnar DBMS

- **ClickHouse**: MergeTree family of LSM-like engines with columnar parts; real-time OLAP.
- **DuckDB**: embedded columnar OLAP; Parquet-native; runs in-process like SQLite.
- **Snowflake, BigQuery, Redshift**: cloud columnar warehouses; storage-compute separation; Parquet/ORC internally.
- **Apache Druid, Pinot**: real-time columnar for event analytics.

### 5.4 Hybrid and HTAP

The row/column boundary is blurring:
- **SingleStore (MemSQL)**: row store for OLTP, columnar for OLAP in same engine.
- **TiDB**: TiKV row store + TiFlash columnar replicas for HTAP.
- **SQL Server**: columnstore indexes alongside rowstore; batch mode execution.
- **PostgreSQL**: `cstore_fdw`, columnar extensions (Citus columnar, Hydra), and upcoming native columnar in PG18 discussions.
- **DuckDB**: reads both row (SQLite) and columnar (Parquet) seamlessly.

## 6. Compression

Compression reduces I/O and memory at CPU cost. Techniques:

- **Dictionary encoding**: replace repeated strings with integer codes—excellent for low-cardinality columns.
- **Run-length encoding (RLE)**: store (value, count) pairs—excellent for sorted/clustered columns.
- **Delta encoding**: store differences between consecutive values—excellent for timestamps, sequences.
- **Bit-packing**: store integers in minimal bits (e.g., 3 bits for values 0–7).
- **Frame-of-reference**: store values as offset from min with fixed bit width.
- **General-purpose codecs**: LZ4 (fast, ~2×), Zstd (balanced, ~3×), Snappy (fastest), gzip (slowest, best ratio). Applied per-page or per-column-chunk.

Columnar formats achieve 5–20× compression; row stores 2–4×. This directly translates to query speed on I/O-bound workloads.

## 7. Record and Page-Level Details

- **Page header**: page id, LSN (for WAL), free space pointer, tuple count, flags.
- **Line pointer array**: Postgres heap pages have 24-byte line pointers; tuples are stored from page end backward.
- **HOT updates** (PostgreSQL): if updated columns aren't indexed, new tuple version placed on same page to avoid index updates—enables index-only scans to remain valid.
- **Fill factor**: percentage of page left free for updates (PostgreSQL `fillfactor`, InnoDB `innodb_fill_factor`). Lower fillfactor reduces page splits on update-heavy tables.
- **TOAST threshold**: values >2KB compressed; >~2KB after compression moved out-of-line.
- **Page compression**: PostgreSQL `page_compression` (PG14+) compresses page images before WAL; transparent to queries.

## 8. A Worked Page-Layout Example

Take a PostgreSQL heap page (default 8 KB) holding rows from `orders(order_id BIGINT, customer_id INT, order_date DATE, total NUMERIC(12,2), status VARCHAR(16))`. A typical tuple is ~50 bytes including the 23-byte `HeapTupleHeader` (t_xmin/t_xmax transaction IDs for MVCC, t_ctid self-pointer, t_infomask bits). With ~24 bytes of line-pointer array overhead amortized, roughly 8,192 / ~75 ≈ 100 tuples fit per page.

Now apply an update `SET status='shipped'` under MVCC: PostgreSQL does not overwrite the old tuple—it appends a *new* tuple version (with a new `t_xmin`) on the same page if space allows (HOT update) or on another page, leaving the old version for readers until vacuum removes it. Consequences:

- An update-heavy table can contain 2–5× more tuple versions than live rows between vacuums; `pg_stat_user_tables.n_dead_tup` exposes this.
- `fillfactor=70` reserves 30% of each page for future versions, reducing page splits and index churn at the cost of ~30% more pages.
- `ORDER BY`-heavy workloads suffer because MVCC versions are physically scattered; index-only scans degrade as visibility-map bits require heap fetches.

Compare InnoDB: clustered index on primary key, secondary indexes store PK values, undo log (not WAL-visible versions) enables MVCC via read views; updates are in-place with undo records, so no dead-tuple accumulation but page splits and undo-log growth instead. The same logical UPDATE produces fundamentally different physical artifacts—this is why "PostgreSQL vs MySQL" debates must start at the storage engine, not the SQL surface.

## 9. I/O Patterns and the Hardware Reality

Modern storage hierarchy numbers (approximate, 2024-era): L1/L2 cache ~1–4 ns, DRAM ~80 ns, NVMe SSD random 4K read ~50–100 µs (≈100× DRAM latency but ~100,000× throughput vs HDD), HDD random I/O ~10 ms. A sequential SSD read streams at ~3–7 GB/s; HDD ~150–250 MB/s. Three implications:

1. **Random I/O is the enemy.** A B-tree lookup is O(log n) page reads — for a 1 TB index with 8 KB pages and fanout ~500, that's ~3–4 page reads, of which the leaf is random. SSDs shrink the penalty but don't remove it; that's why buffer pools exist.
2. **Sequential I/O is nearly free.** Full scans, compaction, and columnar vectorized scans all monetize sequentiality. LSM compaction is essentially "pay sequential I/O now to avoid random I/O later."
3. **fsync is expensive.** A commit's durability cost is dominated by WAL fsync (~hundreds of µs on consumer SSDs, mitigated by group commit batching). This is why `synchronous_commit=off` exists and why benchmarks without fsync are meaningless for durability claims.

## 10. Exercises

1. **Page math.** Estimate tuples-per-page for a table with known column types under PostgreSQL heap layout. Then estimate the page count for 10M rows and the index size for a B-tree on one `BIGINT` column.

2. **HOT update analysis.** Given a workload updating only non-indexed columns, explain why PostgreSQL can keep index-only scans valid while a naive MVCC design could not. What breaks HOT updates (hint: indexed-column updates)?

3. **LSM write amplification.** With size-tiered compaction and 10× size ratio, compute the write amplification factor for a leveled LSM. Compare to B-tree in-place updates under the same write pattern.

4. **Columnar selection.** A 500 GB fact table is queried both by point lookups (order status) and aggregations (daily revenue). Argue for row vs column storage, or a hybrid, citing specific I/O characteristics.

5. **Buffer pool sizing.** A workload has 50 GB working set on a 64 GB host. PostgreSQL `shared_buffers` default is 128 MB. Explain why that's not the whole story (`OS page cache` does most buffering) and when you'd raise `shared_buffers` anyway.

## 11. Summary

Storage engines are where theory meets hardware. The B-tree vs LSM choice determines write/read trade-offs; the row vs column choice determines OLTP vs OLAP fitness; compression determines effective capacity; buffer management determines hit rates. Modern systems increasingly blur these boundaries—HTAP engines, hybrid formats, disaggregated storage—but the fundamentals remain: minimize I/O, exploit sequential access, compress aggressively, and cache intelligently.

## 12. The Write Path, End to End

Tracing a single `UPDATE` through a B-tree engine (PostgreSQL-style) makes the pipeline concrete:

1. **Parse/plan**: the executor locates the row via index or seq scan; under MVCC it finds the live tuple version and creates a *new* version (old version retained for readers).
2. **WAL record**: before touching the heap page, the change is appended to the WAL buffer as a physical page-delta record (or full-page image if first touch since checkpoint).
3. **Group commit flush**: at `COMMIT`, the WAL buffer is fsync'd (grouped with other concurrent commits via `commit_delay`/`commit_siblings`); only then is the commit acknowledged to the client.
4. **Page modification**: the heap page and every affected index page are updated in the buffer pool and marked dirty; their `pd_lsn` advances to the WAL LSN.
5. **Lazy page write**: dirty pages are flushed by the background writer, by eviction, or at checkpoint — in any order, because WAL already guarantees durability.
6. **Index maintenance**: for each indexed column that changed, the corresponding B-tree gets a delete+insert (or HOT optimization avoids this entirely when no indexed column changed and the new version fits on the same page).
7. **Visibility map**: set when all tuples on a page are visible to all snapshots, enabling index-only scans later.

The same logical UPDATE in an LSM engine looks different: it appends `(key, new_value)` to the memtable and a delete-tombstone/old-value entry to the WAL; no page is modified in place. The memtable flushes later as an SSTable; compaction eventually merges the new value over the old. The write is *cheaper at commit time* (pure append) but *more expensive amortized* (every level of the LSM rewrites the key).

## 13. TOAST and Large-Value Storage

PostgreSQL's **TOAST** (The Oversized-Attribute Storage Technique) handles values exceeding ~2KB: the value is compressed (LZ) and, if still too large, moved to a separate TOAST table with its own index, leaving a ~18-byte pointer in the main tuple. Consequences:

- Indexes and scans stay narrow; `SELECT` of a toasted column fetches the out-of-line chunk only when needed.
- TOAST tables are themselves heap tables with their own pages — deeply nested toasting is prevented by design (TOAST relations can't be toasted).
- UPDATE of a toasted column rewrites the toast chunk; short updates to large values are expensive — a reason to store blobs in object storage with a reference column instead.
- `ALTER TABLE ... ALTER COLUMN ... SET STORAGE` (PLAIN/EXTENDED/EXTERNAL/M MAIN) controls whether values are compressed/inline/out-of-line.

MySQL InnoDB has the analogous **overflow pages**: values exceeding half a page (~8KB) spill to separately allocated overflow pages, chained if needed. Oracle uses LOB segments; SQL Server uses row-overflow and LOB allocation units.

## 14. Columnar Encoding Walkthrough

Columnar compression exploits three regularities: repetition (dictionary), locality (RLE, delta), and bounded range (bit-packing, frame-of-reference). A worked example on a `ts` timestamp column sorted ascending, values `1000, 1004, 1008, 1012, ...`:

- **Dictionary encoding** on `status` (`active`×10^6, `pending`×10^3, `closed`×10^2): store `status → code` map once (3 entries), then codes as 2-bit integers. ~10^6 × 1 byte → ~250 KB plus tiny dictionary.
- **Delta encoding** on `ts`: store first value then gaps (`4,4,4,...`). If gaps are constant, RLE on top compresses to ~nothing. Parquet applies delta encoding to `DELTA_BINARY_PACKED` types.
- **RLE** on sorted `region`: runs `(EMEA, 500000), (US, 300000), (APAC, 200000)` — three records for a million rows.
- **Bit-packing/frame-of-reference** on `qty` ∈ [0,100]: store `qty - min` in 7 bits instead of 32-bit int — 4.5× reduction before general codecs.
- **General codec on top**: Snappy/Zstd applied to the encoded pages squeezes residual entropy; Parquet stacks dictionary + encoding + codec.

The order matters: encodings are applied per column chunk (typically ~1M rows or 1MB), statistics (min/max/null_count) are computed per chunk for predicate pushdown — a `WHERE ts > X` can skip entire row groups whose max(ts) ≤ X without decompressing anything.

## 15. Buffer Pool Hit-Rate Mathematics

Hit rate is the single most predictive storage metric. Model the buffer pool as a cache of capacity $C$ pages serving references with some locality. Under LRU with a working set of $W$ distinct pages:

- If $W \le C$: hit rate → 100% after warmup.
- If $W > C$: hit rate ≈ $C/W$ for uniformly random access (each access has probability $C/W$ of finding its page still cached).

Real workloads aren't uniform — Zipf-like popularity means a small hot set dominates. A 64GB host running PostgreSQL might set `shared_buffers=16GB` while the OS page cache holds the rest; effective hit rate combines both layers. Diagnostics:

```sql
SELECT sum(heap_blks_hit) / (sum(heap_blks_hit) + sum(heap_blks_read)) AS hit_ratio
FROM pg_statio_user_tables;
```

Below ~99% on OLTP, investigate: (a) working set exceeding memory; (b) scan pollution evicting the hot set (mitigate with `pg_prewarm` pinning or larger buffers); (c) index scans that should be index-only but fetch heap pages due to stale visibility maps.

A subtlety: hit ratio alone can mislead. A query touching 10M rows once has terrible per-query I/O even at 99% global hit rate if its pages aren't cached. Measure per-query buffers via `EXPLAIN (ANALYZE, BUFFERS)` — `shared read` vs `shared hit` per node — not just cluster-wide averages.
