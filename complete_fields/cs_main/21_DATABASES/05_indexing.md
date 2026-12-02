---
id: db-05-indexing
title: "Indexing Structures"
domain: databases
subdomain: storage
description: "A survey of database index structures: B+ trees as the dominant ordered index, hash indexes, bitmap indexes, full-text indexes, spatial indexes, learned indexes, and LSM-tree-based indexing for write-heavy workloads. Covers structure, operations, cost analysis, and when each index type is appropriate."
abstract: "This treatise examines the major index families used by database systems. It develops the B+ tree in detail—node layout, search/insert/delete algorithms, split and merge operations, and why it dominates OLTP workloads—then covers hash indexes (equality only), bitmap indexes (low-cardinality columns), full-text inverted indexes (GIN/GiST), spatial indexes (R-trees, GiST), learned indexes (PGM-index, ALEX, RadixSpline), and the way LSM-tree storage engines (RocksDB, Cassandra, LevelDB) organize data differently from B-tree engines. Each family is analyzed for supported operations, space overhead, update cost, and optimal workload."
keywords: [B+ tree, index, hash index, bitmap index, LSM tree, full-text index, learned index, spatial index]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Comer — 'The Ubiquitous B-Tree', ACM Computing Surveys 1979"
  - "Lehman & Yao — 'Efficient Locking for Concurrent Operations on B-Trees', TODS 1981"
  - "Kraska et al. — 'The Case for Learned Index Structures', SIGMOD 2018"
  - "O'Neil et al. — 'The Log-Structured Merge-Bush & Tree', Acta Informatica 1996"
  - "PostgreSQL, MySQL/InnoDB, SQLite documentation"
evidence_class: widely_accepted_practice
related: [db-06-storage-engines, db-04-query-processing, db-07-transactions]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/05_indexing.md
document_type: index
last_reviewed: 2026-11-25
---

# Indexing Structures

## 1. What an Index Is

An index is an auxiliary data structure that maps attribute values to locations of tuples, trading space and write cost for faster lookup. Without indexes, every query scans the entire table ($O(n)$). A well-chosen index reduces lookup to $O(\log n)$ or better. The art of indexing is choosing which indexes to build, which to avoid, and which to maintain automatically.

An index entry typically contains: the indexed key value(s), a pointer to the tuple (physical TID/rowid/RID), and—depending on the design—additional payload columns for covering indexes. Secondary indexes in PostgreSQL store the heap TID and may store index-only-visible columns via `INCLUDE`.

## 2. B+ Trees: The Dominant Ordered Index

The B+ tree is the default ordered index in virtually every OLTP system: PostgreSQL, MySQL/InnoDB, Oracle, SQL Server, SQLite, MongoDB ( WiredTiger default), Redis (as sorted set under the hood uses skiplist, but many KV stores use B+ trees). It generalizes the binary search tree to reduce disk I/O.

### 2.1 Structure

A B+ tree of order $m$ (max children per internal node) has:

- **Internal nodes**: store separator keys and child pointers; no tuple data.
- **Leaf nodes**: store actual key→pointer pairs, linked left-to-right for range scans.
- All leaves at the same depth (perfectly balanced by construction).
- Every key in internal nodes also appears in a leaf (internal keys are copies of leaf keys, not data pointers).

For a table of $n$ tuples with fanout $m \approx 100$–500 (depends on key size and page size; PostgreSQL default 8KB pages give fanout ~100–300 for integer keys), height is $\lceil \log_m n \rceil$. For 1 billion rows with fanout 200: height 4. Each level is one disk page read (cached in memory at upper levels). Compare to binary tree height $\log_2 n \approx 30$.

### 2.2 Operations

**Search**: descend from root comparing keys; at each internal node binary-search the separator array to choose child; at leaf, binary-search for key, follow pointer. $O(\log_m n)$ page reads.

**Insert**: search for leaf, insert key in sorted order. If leaf overflows (> $m$ entries), **split**: divide entries, push median separator up to parent; parent may recursively split. Splits are the main write cost—each insert may cascade. PostgreSQL uses a variant with "fastpath" and bottom-up splits; InnoDB uses page splits with merge thresholds.

**Delete**: remove from leaf; if underflow (< $m/2$ entries), try **redistribute** from sibling; if sibling also underfull, **merge** with sibling, pull separator down. Merges keep tree balanced.

**Range scan**: find leftmost leaf via search, then follow leaf links rightward collecting pointers. This is why B+ trees excel at `WHERE key BETWEEN a AND b` and `ORDER BY key`.

### 2.3 Concurrency

Lehman & Yao (1981) introduced latch crabbing: descend with shared latches, acquire exclusive latches only on the path needed for modification, release parent latches after child is latched (no deadlock). Modern systems add:

- **Rightmost-page optimization** for append-mostly workloads (avoid latch contention on the last leaf).
- **Blink trees** (O'Neil et al., 2011): high fanout via directory of sub-trees, designed for flash/SSD with less latch coupling.
- **Bw-tree** (Leis et al., 2013): update-in-place via delta records chained in memory, avoiding random writes—used in SQL Server Hekaton.

### 2.4 Variants

- **B-tree** (not +): internal nodes store data pointers too; slightly less efficient for range scans (no leaf links) but fewer nodes.
- **Prefix B+ tree**: compress separator keys by storing only distinguishing prefixes—saves space, common in MySQL InnoDB for string keys.
- **Copy-on-write B+ trees**: never update in place; write new nodes and update parent pointers—used in LMDB, WiredTiger (optional), FoundationDB—enables MVCC and crash safety without WAL for the index itself.
- **Fractal tree indexes**: buffer writes in per-level buffers, flush bulk—used in TokuDB (acquired by Percona).

## 3. Hash Indexes

A hash index maps key → bucket via hash function, then probes the bucket. Average $O(1)$ lookup for equality, $O(n)$ worst case. Cannot support range queries, ordering, or prefix matches.

- **Static hashing**: fixed number of buckets; suffers when data grows.
- **Extendible hashing** / **linear hashing**: dynamic bucket splitting without full rehash.
- **In-memory hash tables**: PostgreSQL hash indexes (since 10) are WAL-logged and persistent but still memory-resident during build; Redis dict is the archetype.
- **Partitioned hash**: hash partition the table, each partition has its own hash index.

Use hash indexes only for equality lookups on high-cardinality columns where B+ tree overhead isn't justified, or inside engines (join hash tables, aggregation hash tables are ephemeral hash indexes).

## 4. Bitmap Indexes

A bitmap index stores, for each distinct value of a low-cardinality column, a bit vector of length $n$ (one bit per tuple) marking which tuples have that value.

```
Column 'country':
  US:   1011001010...
  UK:   0100110101...
  DE:   1001000110...
```

Operations: AND/OR/NOT bitwise for multi-predicate queries. `WHERE country='US' AND status='active'` = bitwise AND of two vectors—extremely fast (SIMD-optimized, cache-friendly).

- **Oracle Bitmap Index**: classic; each distinct value gets a bitmap. Compression: roaring bitmaps (chunked, run-length encoded).
- **PostgreSQL**: no native bitmap index type, but the planner *generates* bitmap index scans combining multiple B-tree indexes—called "bitmap index scan" though it's bitmap heap scan over B-tree results.
- **ClickHouse, Druid**: bitmap indexes are first-class for OLAP.

Bitmap indexes are terrible for high-cardinality columns (too many bitmaps, each sparse) and bad for updates (bit must flip in every relevant bitmap). Best for read-heavy dimension columns in warehouses.

## 5. Full-Text and Inverted Indexes

Full-text search requires matching documents by word, phrase, prefix, or fuzzy. The **inverted index** maps term → posting list (doc IDs, positions, frequencies).

- **PostgreSQL `tsvector`/`tsquery`**: GIN (Generalized Inverted Index) and GiST indexes over tsvector. GIN is faster for reads, slower for writes; GiST is balanced.
- **Elasticsearch/OpenSearch**: Lucene's inverted index with BM25 scoring, analyzers (tokenization, stemming, stopwords), and payloads.
- **MySQL FULLTEXT**: InnoDB supports fulltext since 5.6 with ngram parser for CJK.
- **SQLite FTS5**: virtual table with trigram tokenizer for substring search.

Inverted indexes are write-expensive: each document update touches every term's posting list. Segment merging (Lucene) amortizes this.

## 6. Spatial Indexes

Spatial queries (`ST_Contains`, `ST_DWithin`, nearest neighbor) need indexes over geometric objects. Options:

- **R-tree**: balanced tree of bounding boxes; nodes cover minimum bounding rectangles of children. Good for 2D/ND spatial data.
- **GiST (PostgreSQL)**: generalization supporting multiple opclasses including spatial (`gist_geometry_ops`).
- **SP-GiST**: unbalanced, for clustered data.
- **Quadtrees/Geohashes**: recursive space partitioning; simpler but less balanced.
- **H3/S2**: hierarchical hexagonal/polygon grid systems used for geospatial analytics (Uber, Google).

Spatial indexes struggle with high-dimensional data (>10D) due to curse of dimensionality; approximate NN methods (below) handle that.

## 7. Vector and Approximate Nearest-Neighbor Indexes

Embedding vectors (384–3072 dimensions) require finding nearest neighbors by cosine/L2 distance. Exact search is $O(n)$; approximate methods trade recall for speed:

- **HNSW (Hierarchical Navigable Small World)**: graph-based; layered skip-list-like graph where search starts at top layer and descends. Excellent recall/latency trade-off; memory-heavy (stores full graph). Used in pgvector, Qdrant, Weaviate, Milvus.
- **IVF (Inverted File)**: cluster vectors into $nlist$ centroids (k-means); query probes $nprobe$ nearest clusters. Memory-efficient; recall tunable via nprobe.
- **IVF-PQ (Product Quantization)**: compress vectors by splitting into subvectors and quantizing each—10–20× memory reduction; used in Faiss (Facebook), ScaNN (Google).
- **DiskANN/Vamana**: graph indexes optimized for SSD with beam search—good for billion-scale.
- **ScaNN**: anisotropic quantization aware of inner-product geometry; state-of-the-art on billion-scale benchmarks (ANN-Benchmarks).

pgvector adds `ivfflat` and `hnsw` index types to PostgreSQL; as of pgvector 0.5+ HNSW supports iterative index scans for filtered ANN.

## 8. Learned Indexes

Kraska et al. (2018) proposed replacing B-tree search with a learned model (e.g., piecewise linear regression) mapping key → position. The **PGM-index** (Ferragina & Vinciguerra) achieves $O(\log \log n)$ expected search with provable error bounds; **ALEX** (Ding et al., SOSP 2020) adds dynamic insertions via gapped arrays; **RadixSpline** (Microsoft) combines radix partitioning with spline models.

Learned indexes are promising but face practical hurdles: worst-case guarantees, concurrent updates, and the fact that B-tree page layout already exploits hardware well. Production deployments exist (e.g., some cloud KV services, research prototypes) but B+ trees remain dominant.

## 9. LSM-Tree Indexing

LSM-trees (covered fully in treatise 06) organize indexes as a sequence of sorted runs merged in background. "Indexes" in LSM systems (RocksDB, Cassandra, LevelDB, WiredTiger's block-based) are not separate structures—they *are* the storage layout. Bloom filters accelerate point lookups by skipping runs that can't contain a key.

## 10. Index Selection and Maintenance

**When to index**: columns in WHERE/JOIN/ORDER BY; foreign keys; columns in frequent queries. **When not**: low-cardinality columns alone (bitmap or skip scan better), columns rarely queried, write-heavy tables where index maintenance dominates.

**Composite indexes**: order matters—`(a, b)` supports `WHERE a=? AND b=?` and `WHERE a=?`, but not `WHERE b=?` alone. PostgreSQL 11+ can do skip scans on composite indexes; MySQL 8.0 has index skip scan.

**Covering indexes**: include all columns needed by the query to avoid heap fetch. `CREATE INDEX idx ON emp(dept_id) INCLUDE (name, salary)` lets `SELECT name, salary FROM emp WHERE dept_id=10` be index-only.

**Partial indexes**: `WHERE` clause limits which rows are indexed—e.g., only active rows, only recent rows. Smaller, faster, but queries must match the predicate.

**Expression indexes**: index computed expressions like `LOWER(email)` or `created_at::date`.

**Invisible/disabled indexes**: test impact before dropping.

## 11. Index DDL Cookbook

Concrete index definitions and when each wins:

```sql
-- 1. Plain B-tree on a high-cardinality equality/range column
CREATE INDEX idx_orders_customer ON orders(customer_id);

-- 2. Composite index for a known access pattern
--    Supports: WHERE region=? AND order_date>? ; WHERE region=?
--    Does NOT support: WHERE order_date>? alone (leftmost prefix rule)
CREATE INDEX idx_orders_region_date ON orders(region, order_date);

-- 3. Covering index — query never touches the heap
CREATE INDEX idx_emp_cover ON employees(dept_id, last_name)
  INCLUDE (salary, hire_date);

-- 4. Partial index — only index what queries ask for
CREATE INDEX idx_orders_open ON orders(customer_id)
  WHERE status IN ('pending', 'shipped');

-- 5. Expression index — match the query's expression exactly
CREATE INDEX idx_users_lower_email ON users(LOWER(email));

-- 6. Descending / mixed-order index (PostgreSQL 8.3+, MySQL 8.0)
CREATE INDEX idx_events_time_desc ON events(occurred_at DESC);

-- 7. GIN index for JSONB containment / array / full-text (PostgreSQL)
CREATE INDEX idx_orders_payload ON orders USING GIN (payload jsonb_path_ops);
CREATE INDEX idx_docs_fts ON docs USING GIN (to_tsvector('english', body));
```

Verification workflow: `EXPLAIN (ANALYZE, BUFFERS)` before and after. A good index shows `Index Scan`/`Index Only Scan`/`Bitmap Index Scan` instead of `Seq Scan`, `Heap Fetches: 0` for covering indexes, and `Buffers: shared hit` counts proportional to result size rather than table size. For write-heavy tables, watch `pg_statio_user_indexes.idx_tup_read/idx_tup_fetch` (PostgreSQL) to find unused indexes — an index never scanned is pure write amplification.

**Concurrent builds.** `CREATE INDEX CONCURRENTLY` (PostgreSQL) builds without blocking writes but takes longer and can leave an INVALID index on failure—check `pg_index.indisvalid` and `REINDEX` if needed. MySQL `ALGORITHM=INPLACE, LOCK=NONE` similarly avoids table locks on InnoDB. Online DDL is the difference between a maintenance window and a production-safe deploy.

**Index bloat.** B-tree pages fragment under random insert/delete workloads; PostgreSQL needs periodic `REINDEX` or `VACUUM FULL` (which rewrites the table—prefer `pg_repack`). LSM-based systems handle this via compaction automatically at the cost of write amplification (treatise 06).

## 12. Choosing Between Index Types: Decision Table

| Workload pattern | Best structure | Why |
|---|---|---|
| Point lookups + range scans on one column | B+ tree | Ordered leaves give O(log n) search and O(k) range continuation |
| Equality-only, extremely hot key | Hash index | O(1) probe, smaller footprint; no ordering |
| Low-cardinality filters in analytics | Bitmap index | Bitwise AND/OR of bitmaps before heap fetch; terrible for OLTP |
| `LIKE '%foo%'` substring, `tsvector` search | Inverted index | Term → posting lists; positional info enables phrase queries |
| `ST_Contains`, nearest neighbor in 2D/3D | R-tree / GiST | Minimum-bounding-rectangle pruning |
| `ORDER BY` + `LIMIT` pagination | B+ tree on sort key | Avoids filesort; keyset pagination beats OFFSET |
| ANN over embeddings (cosine/L2) | HNSW or IVF-PQ | Graph/partitioned approximate search; recall/latency trade-off |
| Write-heavy LSM storage | The LSM itself | Sorted runs + Bloom filters; no separate index needed |
| JSON containment `@>` | GIN (jsonb_path_ops) | Signature-based matching; smaller than default opclass |
| Unique constraint enforcement | B-tree unique index | The index *is* the constraint—atomicity via uniqueness check |

## 13. Exercises

1. **Index design.** Given a `telemetry(host_id, ts, cpu, mem)` table queried by `WHERE host_id=? AND ts BETWEEN ? AND ? ORDER BY ts DESC LIMIT 100`, design the optimal index. Explain why column order matters and what `EXPLAIN` output would confirm it.

2. **Covering index trade-off.** A covering index on `(a) INCLUDE (b,c,d)` is 3× wider than the base table's narrow index. Quantify when it still wins (hint: heap fetch random I/O vs index-only scan sequential I/O).

3. **Partial index correctness.** Write a partial index for "unshipped orders" and a query that accidentally cannot use it. Explain the implication-match rule.

4. **LSM vs B-tree maintenance.** Compare `REINDEX`/`VACUUM` costs in PostgreSQL against compaction in RocksDB: which amortizes better under 90% writes, and why?

5. **Vector index recall.** An HNSW index with `ef_search=40` returns 95% recall@10. Describe a workload where you'd raise `ef_search` and one where you'd lower it, and what metric you'd monitor.

## 14. Summary

Indexing is the highest-leverage performance tool in a DBMS. B+ trees remain the workhorse for ordered access; hash indexes serve equality; bitmaps serve low-cardinality analytics; inverted indexes serve text; R-trees serve space; HNSW/IVF serve vectors; learned indexes are the frontier. The LSM vs B-tree choice determines the entire storage engine's personality—write-optimized vs read-optimized, update-in-place vs copy-on-write. Choosing and maintaining indexes is both an art (understanding workload) and a science (statistics, cost models).

## 15. B+ Tree Split Walkthrough

A concrete insertion trace makes the mechanics tangible. Consider a B+ tree leaf capacity of 4 entries (real systems use hundreds; the numbers are illustrative). Keys arrive: 10, 20, 30, 40, 50.

After inserting 10, 20, 30, 40 the leaf is full: `[10, 20, 30, 40]`. Inserting 50 overflows it. The split:

1. Sort the 5 entries: `[10, 20, 30, 40, 50]`.
2. Split point: median (30) is pushed **up** to the parent as a separator; the leaf keeps entries below it.
3. Left leaf: `[10, 20]`; right leaf: `[40, 50]`; separator 30 in the parent.
4. All leaves link left-to-right, so a range scan `WHERE k BETWEEN 10 AND 50` starts at the leftmost leaf via tree descent and follows the sibling link through the right leaf—no second tree descent.

Why push the median *up* rather than keep it in a leaf? Because internal-node separators are copies, not data holders: key 30 still exists as a leaf entry in the right leaf (B+ tree convention). A search for 30 descends to the separator's right child, then binary-searches the leaf. This guarantees every search terminates at a leaf containing the answer—internal nodes never store tuple pointers.

Deletion mirrors this: removing entries until a leaf drops below the minimum occupancy (typically half full) triggers either **redistribution** (borrow entries from a sibling, adjust separators) or **merge** (absorb the sibling, delete the separator from the parent). Merges can cascade upward; a root with one child is collapsed, shrinking tree height.

The practical consequences:

- **Sequential inserts are cheap**: appending to the rightmost leaf rarely splits; random-order inserts cause ~50% more splits and produce ~70%-full pages (the B-tree space overhead).
- **Fill factor matters**: PostgreSQL `fillfactor=90` leaves 10% free space per page so updates can stay HOT; InnoDB `innodb_fill_factor=15` (default) reserves room aggressively for updates.
- **Rightmost contention**: append-heavy workloads (timestamps, auto-increment IDs) all hit the last leaf's latch. Systems mitigate with rightmost-page optimizations (latch-free descent on the right edge) or partitioning.

## 16. Index Intersection, Skip Scans, and Bitmap Combinations

Three lesser-known access strategies deserve attention:

**Bitmap index scan (PostgreSQL).** When a query's predicates match many scattered rows, two separate index scans returning thousands of TIDs would cause thousands of random heap fetches. Instead, PostgreSQL runs both indexes, ANDs/ORs the resulting TID bitmaps, sorts the TIDs by page number, and fetches each heap page once—turning random I/O into near-sequential I/O. This is why medium-selectivity queries (matching 1–10% of a table) often choose bitmap scans over plain index scans even when both indexes exist.

**Index intersection (MySQL).** MySQL can intersect multiple single-column indexes: `WHERE a=1 AND b=2` with indexes on `a` and `b` separately can merge the two row-id sets and fetch matching rows. This trades a potentially wider composite index for flexibility—useful when query patterns vary.

**Skip scan / index skip scan (PostgreSQL 18, MySQL 8.0, Oracle).** A composite index `(region, status)` normally requires a `region` predicate to be useful. Skip scan iterates over distinct values of the leading column internally, effectively performing a mini-index-scan per leading value—turning `WHERE status='shipped'` into N range probes. It's a fallback when no better plan exists, not a replacement for correct index design.

**Loose index scan for `DISTINCT`/`GROUP BY`.** `SELECT DISTINCT region FROM sales` can be answered by walking only the leaf pages and emitting a row per distinct key change—O(distinct values) instead of O(table rows). PostgreSQL doesn't do this natively; MySQL does for `MIN`/`MAX`/`DISTINCT` on indexed columns.

## 17. Bitmap Index Compression: Roaring Bitmaps

Naive bitmap indexes store one bit per tuple per distinct value: a table with 1 billion rows and 10,000 distinct values needs 10,000 × 125 MB ≈ 1.25 TB of bitmaps—prohibitive. Real systems compress aggressively:

- **Roaring bitmaps** partition the bitmap into 65,536-bit containers (8 KB each). Each container stores either a sorted array of 16-bit values (when sparse, <4096 entries) or a 8 KB bitset (when dense). A mostly-empty container costs ~2 bytes per set bit rather than 8 KB. Oracle and many analytics engines (ClickHouse, Druid, Pinot) use Roaring or similar schemes.
- **Word-aligned hybrid (WAH)** and **EWAH** compress runs of identical words—excellent for clustered/sorted columns where each value's bitmap is a contiguous run of 1s.
- **Concise** bitmaps (Google) offer similar trade-offs with simpler encoding.

The compression win is dramatic for skewed low-cardinality columns: a `country` column with 200 values over 1B rows needs roughly `200 × compressed_runs`. If each country occupies contiguous row ranges, each bitmap compresses to a few hundred bytes of run-length data.

This is why bitmap indexes remain competitive in warehouses: the compressed form often fits in memory even when the table doesn't, and SIMD bitwise AND across containers evaluates multi-column predicates at memory bandwidth.
