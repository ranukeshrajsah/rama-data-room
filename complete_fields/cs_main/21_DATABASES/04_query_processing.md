---
id: db-04-query-processing
title: "Query Processing and Optimization"
domain: databases
subdomain: internals
description: "How a DBMS transforms a declarative SQL query into an efficient execution plan: parsing and semantic analysis, translation to relational algebra, logical optimization (rewriting via equivalence rules), physical optimization (access path selection, join algorithms, cost models), execution strategies (pipelining, vectorization, parallelism), and the statistics infrastructure that makes cost-based optimization possible."
abstract: "This treatise follows a query through the complete pipeline of a modern query processor. It covers parsing, binding, and translation to algebra; the catalog and statistics that feed optimization; the principal logical rewrite rules (selection pushdown, projection elimination, join reordering); physical plan enumeration and cost models; join algorithms (nested loop, hash, sort-merge); pipelined vs. materialized vs. vectorized execution; parallel and distributed execution; and adaptive techniques (plan invalidation, runtime feedback, learned optimizers)."
keywords: [query optimizer, query processing, cost-based optimization, join algorithms, execution plan, statistics, cardinality estimation]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Selinger et al. (1979), 'Access Path Selection in a Relational Database Management System', SIGMOD"
  - "Chaudhuri — 'An Overview of Query Optimization in Relational Systems', PODS 1998"
  - "Idreos, Kersten, Manegold — 'Database Cracking', CIDR 2007"
  - "PostgreSQL, MySQL, SQL Server query optimizer documentation"
evidence_class: widely_accepted_practice
related: [db-02-relational-model, db-03-sql, db-05-indexing, db-06-storage-engines]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/04_query_processing.md
document_type: document
last_reviewed: 2026-11-25
---

# Query Processing and Optimization

## 1. The Problem

A SQL query is a declarative specification. The DBMS must choose, among astronomically many equivalent execution strategies, one that minimizes a cost—usually response time, sometimes throughput or resource consumption. For a join of $n$ relations there are $\frac{(2n)!}{n!(n+1)!}$ binary join trees (Catalan numbers grow super-exponentially), each with $n!$ orderings of inputs, each join with several algorithm choices. A 10-table join has roughly $10^{15}$ candidate plans. The optimizer cannot enumerate them; it must prune intelligently using statistics and heuristics.

## 2. Pipeline Overview

```
SQL text
  → Parser (syntax tree)
  → Binder/Validator (resolve names, types, privileges)
  → Translator (algebra expression tree)
  → Logical optimizer (rewrite to canonical form)
  → Physical planner (enumerate access paths & join orders)
  → Cost model (estimate I/O + CPU for each candidate)
  → Execution plan (operators: scan, join, aggregate, sort)
  → Executor (pipelined/vectorized/parallel operators)
```

The boundary between logical and physical optimization is blurred in modern systems; PostgreSQL's planner does both in one pass over the query tree, while SQL Server separates them more distinctly.

## 3. Parsing, Binding, and Translation

The parser produces an abstract syntax tree. The binder resolves table names to catalog entries, checks column existence and types, resolves functions, and validates privileges. The translator converts the AST to a tree of relational operators: scans (`TableScan`, `IndexScan`), selections, projections, joins, aggregates, sorts, set operations.

Example translation:

```sql
SELECT d.name, COUNT(*) AS n
FROM dept d JOIN emp e ON e.dept_id = d.dept_id
WHERE e.salary > 50000
GROUP BY d.name
```

→

```
Aggregate(groupBy=[d.name], aggs=[COUNT(*)])
  Project[d.name]
    Join(e.dept_id = d.dept_id)
      Scan(dept) AS d
      Select(salary > 50000)
        Scan(emp) AS e
```

The optimizer then transforms this tree.

## 4. Statistics: The Fuel of Cost-Based Optimization

Without statistics, the optimizer is blind. Modern systems collect:

- **Table cardinality** (row count), updated by ANALYZE (PostgreSQL) or auto-stats (MySQL InnoDB).
- **Column statistics**: most-common-values (MCV) lists with frequencies, histograms (equal-width or equi-depth), null fraction, distinct count (ndistinct), correlation with physical order.
- **Index statistics**: index size, clustering factor.
- **Multi-column statistics** (PostgreSQL extended statistics): correlations between columns that single-column stats miss—critical for `WHERE a=1 AND b=2` when a and b are correlated.
- **Expression statistics**: statistics on computed expressions used in WHERE clauses.

PostgreSQL's planner uses these to estimate selectivity of predicates: `P(a=5 AND b='x') ≈ P(a=5) × P(b='x')` assuming independence—an assumption that fails badly with correlated columns, motivating extended statistics. MySQL's optimizer historically relies more on index dives and less on histograms; SQL Server maintains rich multi-column stats and density vectors.

Statistics staleness is the #1 cause of plan regressions. Auto-analyze thresholds (PostgreSQL: 50 + 0.1×rows changed) balance freshness vs. cost.

## 5. Logical Optimization: Rewrite Rules

Logical optimization applies equivalence-preserving transformations to produce a canonical, simplified expression.

### 5.1 Selection pushdown

Move selections as close to the scans as possible:

```
Join(Select(A), B)  →  Select(Join(A, B))   is WRONG direction;
correct:  Join(A, B) with predicate pushed → Scan(A filtered) ⋈ Scan(B filtered)
```

Predicate `e.salary > 50000` applies only to `emp`, so it becomes a selection directly above the `emp` scan, enabling index use. For outer joins, predicates on the null-supplying side can only be pushed into the WHERE of that side, not across the join.

### 5.2 Projection elimination

Remove unnecessary columns early. If only `name` and `dept_id` are needed downstream, intermediate operators carry only those, reducing I/O and memory.

### 5.3 Join reordering

The commutativity and associativity of inner joins mean any binary tree is equivalent. The optimizer chooses order by estimated intermediate cardinalities: place selective joins and small tables first. PostgreSQL uses dynamic programming for up to ~12 relations then falls back to greedy heuristics; SQL Server uses a bushy-tree search with memoization.

### 5.4 Other rules

- **Constant folding**: evaluate `1+1`, `x*0` at plan time.
- **Predicate implication**: if `a=5` is present, `a>0` is redundant.
- **Empty relation elimination**: `WHERE false` short-circuits.
- **Subquery unnesting/decorrelation**: convert correlated subqueries to joins (PostgreSQL's `pull_up_subqueries`).
- **Aggregate pushdown**: push aggregates through joins when safe (e.g., `SUM` over a FK join distributes).
- **Join elimination**: remove joins to tables whose columns are unused (e.g., joining a dimension table only to check existence can sometimes be replaced by `EXISTS`).

## 6. Physical Optimization: Access Paths and Join Algorithms

### 6.1 Access paths

For each table reference, the planner enumerates:

- **Seq Scan**: read all pages; best for small tables or low-selectivity predicates.
- **Index Scan**: B-tree traversal to matching range; best for selective predicates.
- **Index Only Scan**: all needed columns in the index (covering index); avoids heap fetch.
- **Bitmap Index Scan** (PostgreSQL): collect TIDs from index, sort, fetch pages—good for medium selectivity where many scattered rows match.
- **Index Scan with ordering**: if index order satisfies ORDER BY, avoid sort.

### 6.2 Join algorithms

**Nested Loop**: for each row of outer, scan/probe inner. Cost $O(|A| \times |B|)$. Best when inner is tiny or indexed: for each outer row, an index lookup on inner. Variants: index nested loop (inner accessed via index), block nested loop (cache inner block in memory).

**Hash Join**: build hash table on smaller relation, probe with larger. Cost $O(|A| + |B|)$. Best for large equi-joins without index; cannot handle inequality joins efficiently (needs special handling).

**Sort-Merge Join**: sort both inputs on join key, merge. Cost $O(n \log n)$. Handles inequality joins (`<`, `BETWEEN`) and produces sorted output.

The optimizer chooses per join based on cardinalities, available indexes, memory, and whether input is already sorted.

### 6.3 Cost model

Cost = $\sum$ (pages read × page_cost + rows processed × cpu_cost + rows returned × tuple_cost). PostgreSQL's default costs: seq_page_cost=1.0, random_page_cost=4.0 (historically; on SSDs should be ~1.1), cpu_tuple_cost=0.01, cpu_index_tuple_cost=0.005, cpu_operator_cost=0.0025. These constants matter: random_page_cost=4 overestimates SSD seeks by 4×, biasing plans toward seq scans.

## 7. Execution Strategies

### 7.1 Iterator (pull) model

Each operator implements `next()` returning one tuple. Volcan-style: tuple-at-a-time, simple, but per-tuple overhead is high (function calls, tuple formation). Used in PostgreSQL and most classic systems.

### 7.2 Vectorized (push/batch) model

Operators process batches of 1024–4096 tuples in columnar format, amortizing per-tuple overhead. Used in DuckDB, ClickHouse, vectorized SQL Server, Presto/Trino. Typically 5–10× faster on analytical queries.

### 7.3 Pipelining vs materialization

Operators either stream results (pipeline breakers like sorts, aggregates materialize) or materialize fully. Pipelining reduces memory but requires re-execution if an outer operator restarts (e.g., nested loop re-probes inner).

### 7.4 Parallel execution

Partition data across threads/processes. Strategies: partition-wise join (join partitions independently), exchange operators (redistribute rows), parallel scans. Degree of parallelism chosen by cost; too much parallelism causes overhead (coordination, memory contention).

## 8. Plan Caching and Adaptive Execution

Prepared statements cache plans; parameters may change selectivity dramatically (e.g., `WHERE id = $1` with $1 sometimes matching 1 row, sometimes 1M). Solutions:

- **Generic plans** (plan once, reuse) vs **custom plans** (replan per execution) — PostgreSQL chooses after 5 executions.
- **Adaptive execution**: SQL Server's Adaptive Query Processing (batch mode adaptive joins, memory grant feedback), Oracle's adaptive plans, PostgreSQL 18's incremental sort and memoize.
- **Plan invalidation**: DDL, ANALYZE, or significant data change invalidates cached plans.

## 9. Modern Extensions

- **Learned/cardinality estimation**: neural nets or gradient-boosted models predicting selectivity from query features (e.g., PostgreSQL's `pg_hint_plan` isn't learned, but research systems like Lero, Bao, Neo use ML). Production adoption is limited but growing.
- **Automatic indexing**: systems like Azure SQL Database and Oracle Auto Index create indexes based on workload; SQLite's automatic indexing is query-local.
- **Materialized view auto-selection**: systems recommend or automatically create materialized views for recurring query patterns (SQL Server Indexed Views, PostgreSQL pg_ivm, commercial tools like Octopus).
- **Result caching**: memoize query results keyed by SQL text + parameters + table versions (PostgreSQL `pg_prewarm`-like extensions, Redis-backed caches).

## 10. Debugging and Profiling

`EXPLAIN` (PostgreSQL: `EXPLAIN ANALYZE`, `EXPLAIN (ANALYZE, BUFFERS, VERBOSE)`) shows the plan with actual vs estimated row counts—the key diagnostic. A large gap between estimated and actual rows signals stale statistics or independence-assumption failure. `EXPLAIN` output format varies: PostgreSQL shows tree with costs, MySQL `EXPLAIN FORMAT=JSON` or `EXPLAIN ANALYZE`, SQL Server shows graphical/estimated vs actual plans.

## 11. A Worked EXPLAIN ANALYZE Walkthrough

Reading an execution plan fluently is the single highest-leverage skill in database performance work. Consider this PostgreSQL output for a join-heavy analytics query:

```
Hash Join  (cost=12400.50..38920.75 rows=182340 width=48) (actual time=42.1..812.4 rows=178912 loops=1)
  Hash Cond: (o.customer_id = c.cid)
  ->  Seq Scan on orders o  (cost=0.00..21050.00 rows=520000 width=32)
        Filter: (order_date >= '2025-01-01')
        Rows Removed by Filter: 318000
  ->  Hash  (cost=8900.00..8900.00 rows=280000 width=24)
        ->  Seq Scan on customer c  (cost=0.00..8900.00 rows=280000 width=24)
              Filter: (region = 'EMEA')
              Rows Removed by Filter: 92000
Planning Time: 4.213 ms
Execution Time: 845.6 ms
```

Decode it bottom-up, right-to-left:

1. **The scans.** Both inputs are sequential scans with filters. `orders` scanned 838,000 rows and kept 520,000 after the date filter—1.6× amplification, meaning the filter is not very selective and, more importantly, there is no index on `order_date` (or the optimizer judged a seq scan cheaper). `customer` kept 280,000 of 372,000; `region='EMEA'` is barely selective, so a bitmap/index scan would not help.

2. **The hash build/probe.** The hash join builds a hash table on the *smaller* input (`customer`, 280K rows) and probes with `orders` (520K rows). Cost 38,920 vs alternatives the optimizer rejected: nested loop would be 520K × lookup ≈ far worse; merge join would need sorting both sides. `actual time=42.1..812.4` shows the join consumed ~770 ms—almost all of the 845 ms total.

3. **Row estimate quality.** Estimated 182,340 vs actual 178,912 — excellent. When estimates diverge by 10× or more (say estimated 50K, actual 2M), suspect: (a) stale statistics — run `ANALYZE`; (b) correlated predicates the independence assumption multiplies wrongly; (c) skewed data (a few hot `customer_id` values).

4. **Where the time went.** 845 ms for ~700K scanned rows ≈ 1.2 µs/row—reasonable for a seq scan on cold-ish buffers. The fix is not a better join; it is reducing rows scanned: a partial index on `orders(order_date) WHERE order_date >= '2025-01-01'`, monthly partitioning with partition pruning, or pre-aggregating.

5. **Buffers and I/O.** `EXPLAIN (ANALYZE, BUFFERS)` adds shared hit/read blocks. If `read=` dominates `hit=`, the working set exceeds `shared_buffers` — the remedy is memory, caching layers, or columnar storage, not plan changes.

A second example shows a classic mistake: an `OR` across two columns defeats index use, and the optimizer correctly falls back to seq scan. Rewriting as `UNION ALL` of two indexed branches produces two index scans plus an append — the optimizer then has a real choice.

## 12. Optimization in Other Engines

The pipeline generalizes but details differ:

- **MySQL/InnoDB.** `EXPLAIN` shows `type` (const, ref, range, index, ALL), `key`, `rows`, `Extra` (`Using index`, `Using temporary`, `Using filesort`). The optimizer is cost-based since 5.7 but statistics are coarser; `ANALYZE TABLE` updates them. Derived tables are merged when possible; otherwise materialized.
- **SQL Server.** Distinguishes *estimated* plans (compile-time, from statistics) from *actual* plans (runtime, with row counts). Plan guides and Query Store capture regressions across upgrades. The optimizer considers ~hundreds of alternatives via a genetic-search-like memo structure for large queries.
- **Oracle.** Cost-based with dynamic sampling for unknown stats; adaptive plans re-optimize mid-execution when cardinality estimates prove wrong (a rare feature — most systems replan only at statement boundaries). `DBMS_XPLAN.DISPLAY_CURSOR` gives the richest output.
- **Distributed engines (Spark SQL, Trino, BigQuery).** Same logical pipeline, but the "storage" is object storage and statistics live in metastore histograms; join strategy choice (broadcast vs shuffle) depends on data size thresholds and is often the dominant cost. Predicate pushdown through the connector layer is where most tuning effort goes.
- **Vectorized engines (ClickHouse, DuckDB, Velox-based).** Physical operators process columnar batches of thousands of rows; the optimizer must additionally choose vectorized vs row-wise kernels and manage per-operator memory budgets.

## 13. Exercises

1. **Plan reading.** Run `EXPLAIN (ANALYZE, BUFFERS)` on a join query in PostgreSQL. Identify: which side of the join is build vs probe, whether any node's actual rows diverge from estimates by >5×, and the total shared hit vs read blocks. Propose one change (index, rewrite, or statistics refresh) and re-measure.

2. **Statistics experiment.** Insert 10,000 skewed rows (90% with `region='US'`), run a query with and without a fresh `ANALYZE`, and observe how the plan changes. Explain the mechanism.

3. **Join-order reasoning.** Given three tables A(1M rows), B(10K), C(500K) with join selectivities, argue which join order a cost-based optimizer would pick and why a nested-loop-with-index plan might beat a hash join for one specific ordering.

4. **Rewrite for pushdown.** Take a query with a `CASE` expression or user-defined function in `WHERE` and rewrite it so predicates can be pushed to the scan. Verify with `EXPLAIN` that the filter moved.

5. **Adaptive vs static.** Research one system's adaptive execution feature (Oracle adaptive plans, SQL Server deferred compilation, PostgreSQL 18's incremental sort is not adaptive but plan invalidation on stats change is). Write a paragraph on when mid-execution re-optimization pays versus when it adds risk.

## 14. Further Topics: Cost Models and Robustness

A cost model is only as good as its statistics. The canonical cost formula for a nested-loop join is `|outer| × cost_per_probe(inner)`, for hash join `|build| + |probe| + hash_overhead`, for merge join `sort_cost(left) + sort_cost(right) + merge_cost`. These formulas assume uniform distribution and independence—assumptions that fail spectacularly on correlated columns (e.g., `city` and `zip_code` are not independent) and skewed data (a few customers generate 50% of orders).

Modern mitigations:

- **Histograms and most-common-values (MCV) lists**: PostgreSQL stores up to 100 MCVs per column plus a histogram for the rest. MCVs capture skew; histograms capture distribution shape. Multi-column statistics (`CREATE STATISTICS`) capture correlation between column pairs.
- **Extended statistics**: functional dependencies between columns (`zip → city`) let the optimizer avoid double-counting selectivity.
- **Adaptive execution**: SQL Server's adaptive joins switch between nested-loop and hash join mid-query based on actual row counts; Oracle adaptive plans do similar at compile time with runtime statistics feedback; PostgreSQL 18 adds incremental sort and better memoization for partitioned queries.
- **Plan invalidation**: PostgreSQL re-plans cached plans when table statistics change significantly (`plan_cache_mode` controls this). Stale plans after bulk loads are a classic production incident—always `ANALYZE` after large data changes.

The robustness frontier is **learned query optimization**: use machine learning to predict cardinalities and plan costs from query features, training on historical execution data. Systems like Neo (MIT), Bao (Berkeley), and Lero (CMU) demonstrate 2–10× improvements over traditional cost models on hard queries, though production adoption remains limited by interpretability and maintenance concerns.

## 15. Exercises — Additional Problems

6. **Cost model sensitivity.** A hash join's cost is dominated by build-side size. Given a query joining a 1M-row table to a 1K-row table, explain why the optimizer should always build on the smaller side and what happens if statistics are wrong by 10×.

7. **Plan stability.** A query is fast today but slow next week. List five reasons a cached plan can degrade (stats drift, data growth, parameter sniffing, index changes, hardware change) and the diagnostic for each.

8. **Vectorized vs row-at-a-time.** Explain why columnar batch processing (processing 1,024 rows at once) is faster than row-at-a-time even on the same data. What operations benefit most (filter, aggregate, join)?

9. **Join algorithm selection.** Given three join algorithms (nested loop, hash, merge) and a workload with (a) tiny outer, huge inner with index; (b) two large unsorted tables; (c) sorted inputs already — recommend the best algorithm for each and justify.

10. **Optimizer limits.** Research a query shape the optimizer handles poorly (e.g., deeply nested correlated subqueries, certain window-function patterns, complex `CASE` expressions). Explain why and suggest a rewrite.

## 16. Summary

Query optimization is the discipline of navigating a combinatorial space of equivalent plans under uncertainty. Its central trade-off: better statistics and more search yield better plans but cost planning time; production systems balance this with heuristics, caching, and adaptive re-planning. The optimizer is where declarative SQL becomes efficient imperative execution—and where most production performance problems ultimately originate.

## 17. Join Enumeration: Dynamic Programming and Pruning

The Selinger et al. (1979) System R optimizer introduced the approach that still underlies most cost-based join ordering: **dynamic programming over subsets**. For a query joining $n$ relations, compute the cheapest plan for every subset $S$ of relations and every "interesting order" (sort order that could satisfy an outer ORDER BY or avoid a sort-merge). The recurrence is:

$$
\text{cost}(S) = \min_{S_1 \cup S_2 = S} \big[ \text{cost}(S_1) + \text{cost}(S_2) + \text{join\_cost}(S_1, S_2) \big]
$$

where the join cost depends on the chosen join algorithm, the cardinalities of $S_1$ and $S_2$, and whether either side is already sorted. There are $2^n$ subsets and $3^n$ ways to partition them, giving $O(3^n)$ work—feasible only for small $n$.

Practical systems prune aggressively:

- **PostgreSQL** uses DP for queries up to `geqo_threshold` relations (default 12); beyond that it switches to **GEQO** (genetic query optimization), a stochastic search that evolves a population of join orders rather than enumerating exhaustively. GEQO sacrifices optimality for planning-time predictability on 20+-table queries.
- **SQL Server** explores bushy trees with a memo structure and a cost-based pruning rule (skip plans exceeding a multiple of the best found).
- **MySQL** historically used a greedy "straight join" optimizer; 8.0 added cost-based join ordering for derived tables and subqueries.

The lesson: exhaustive enumeration is a myth—every production optimizer trades search completeness for planning latency, and the crossover point (where planning time exceeds execution savings) is why `geqo_threshold` exists as a tunable.
