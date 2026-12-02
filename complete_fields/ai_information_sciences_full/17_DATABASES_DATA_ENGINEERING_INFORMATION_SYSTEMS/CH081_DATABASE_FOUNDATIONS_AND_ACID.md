---
domain_id: AIIS-17-081
title: "Database Foundations: Models, SQL, Normalization, Transactions, and ACID"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [relational model, SQL, relational algebra, normalization, transactions, ACID, isolation levels, indexing, query optimization, integrity constraints]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/17_DATABASES_DATA_ENGINEERING_INFORMATION_SYSTEMS/CH081_DATABASE_FOUNDATIONS_AND_ACID.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Database Foundations: Models, SQL, Normalization, Transactions, and ACID

## Abstract

Databases are the information-science infrastructure that stores, organizes, and retrieves structured data with guarantees. This chapter establishes the foundations: the relational model and its mathematical basis in relational algebra; SQL as the dominant declarative query language; integrity constraints and normalization theory that determine how data should be structured to avoid anomalies; indexing structures that make retrieval efficient; query optimization as cost-based search over equivalent plans; and the transaction model with ACID guarantees — atomicity, consistency, isolation, durability — including the formal isolation-level hierarchy, concurrency-control mechanisms (two-phase locking, MVCC), and the failure modes that make distributed extensions necessary (Chapter 83; AIIS-17-083). These foundations remain the reference point against which NoSQL and NewSQL systems are defined.

## Keywords

relational model, SQL, relational algebra, normalization, functional dependency, integrity constraints, transaction, ACID, isolation level, two-phase locking, MVCC, indexing, query optimizer, B-tree

## 1. The Database Problem and the Relational Model

A database management system (DBMS) provides data abstraction, persistence, concurrency control, recovery, and a query interface over shared data [ESTABLISHED]. Before the relational model (Codd, 1970), databases used hierarchical and network models with navigational access; Codd's insight was to expose data as mathematical relations — sets of tuples — manipulated by declarative operations [ESTABLISHED].

### 1.1 Formal Definitions

A **relation schema** $R(A_1, \dots, A_n)$ defines attributes; a **relation instance** is a finite set of tuples $t \in A_1 \times \cdots \times A_n$ [ESTABLISHED]. Relations are sets: no duplicate tuples, no inherent order (order is a presentation concern), and attribute order is fixed by schema but access is by name. This set semantics gives clean algebraic foundations but diverges from SQL's bag semantics (multisets), which permit duplicates and impose order via ORDER BY [ESTABLISHED].

A **database schema** is a set of relation schemas plus constraints; a **database instance** assigns relations to schemas [ESTABLISHED]. **Keys** uniquely identify tuples: a **superkey** is any attribute set functionally determining all attributes; a **candidate key** is a minimal superkey; the **primary key** is the chosen candidate [ESTABLISHED]. **Foreign keys** enforce referential integrity between relations [ESTABLISHED].

### 1.2 Relational Algebra

The five core operators form a complete basis [ESTABLISHED]:

- **Selection** $\sigma_{\theta}(R)$: tuples satisfying predicate $\theta$.
- **Projection** $\pi_{A}(R)$: restrict to attribute set $A$.
- **Union** $R \cup S$, **set difference** $R - S$, **Cartesian product** $R \times S$.
- **Join** $R \bowtie_{\theta} S = \sigma_{\theta}(R \times S)$ — the workhorse operator.

Derived operators include intersection $R \cap S = R - (R - S)$ and division for "for all" queries [ESTABLISHED]. Relational calculus (tuple and domain variants) is declarative and equivalent in power to algebra — Codd's theorem that the two are equally expressive grounds SQL's declarative nature [ESTABLISHED].

### 1.3 SQL

SQL (Structured Query Language; ANSI/ISO standard since 1986) provides declarative DDL (CREATE TABLE, constraints), DML (SELECT/INSERT/UPDATE/DELETE), and DCL (GRANT/REVOKE) [ESTABLISHED]. The SELECT statement is evaluated conceptually as: FROM (joins) → WHERE (selection) → GROUP BY/HAVING (aggregation) → SELECT (projection) → ORDER BY, though optimizers reorder operations freely because the algebra is declarative [ESTABLISHED]. Modern SQL adds window functions, recursive CTEs, JSON types, temporal tables, and full-text/vector extensions [ESTABLISHED]. Despite its age and acknowledged design flaws (three-valued logic, inconsistent NULL semantics, implicit type coercion), SQL remains the universal data interface [ESTABLISHED].

## 2. Integrity Constraints and Normalization

### 2.1 Constraints

Beyond keys, DBMSs support: **NOT NULL**, **CHECK** (predicate), **UNIQUE**, **FOREIGN KEY ... REFERENCES** (referential integrity), **EXCLUSION** (e.g., no overlapping time ranges), and **ASSERTION** constraints [ESTABLISHED]. Constraints are enforced either immediately or deferred to commit; deferred constraints enable complex multi-row updates within a transaction [ESTABLISHED].

### 2.2 Functional Dependencies and Normal Forms

A **functional dependency** $X \to Y$ on schema $R$ means attribute set $X$ determines $Y$: any two tuples agreeing on $X$ agree on $Y$ [ESTABLISHED]. Normal forms eliminate redundancy and update anomalies:

- **1NF:** atomic attribute values (no repeating groups).
- **2NF:** 1NF + every non-key attribute fully dependent on the whole key (no partial dependency).
- **3NF:** 2NF + no transitive dependency ($X \to Y \to Z$ with $Z$ non-key).
- **BCNF:** every determinant is a superkey — stricter than 3NF.
- **4NF/5NF:** eliminate multi-valued and join dependencies.

**Synthesis algorithm** decomposes a relation into 3NF components preserving dependencies and eliminating redundancy; decomposition must be **lossless** (recoverable via natural join) and **dependency-preserving** (enforcing all FDs on components enforces them globally) [ESTABLISHED]. Higher normal forms trade write simplicity for read complexity (more joins), motivating denormalization in practice [ESTABLISHED].

## 3. Storage and Indexing

### 3.1 File Organization

Records are stored in heap files, sorted files, or hashed files; pages (typically 4–16 KB) are the unit of I/O; buffer pools cache pages in memory with replacement policies (LRU variants) [ESTABLISHED]. **Slotted pages** support variable-length records; **write-ahead logging** (WAL) guarantees durability by logging changes before applying them [ESTABLISHED].

### 3.2 Index Structures

- **B-tree/B+ tree:** balanced tree with high fanout (hundreds of keys per node); supports equality, range, and prefix queries in $O(\log_B N)$ page accesses; the dominant index structure [ESTABLISHED]. B+ trees store all data in leaves linked for range scans.
- **Hash indexes:** $O(1)$ equality lookup via hash function; no range support; susceptible to collisions and skew [ESTABLISHED].
- **LSM-trees (Log-Structured Merge-trees):** write-optimized structure buffering writes in memory, flushing sorted runs merged in background; excels at write-heavy workloads (LevelDB, RocksDB, Cassandra); read amplification is the cost [ESTABLISHED].
- **Bitmap indexes:** efficient for low-cardinality columns and data warehouses [ESTABLISHED].
- **GiST/SP-GiST/trigram:** extensible indexes for spatial, text, and custom types [ESTABLISHED].

### 3.3 Index Selection

The optimizer chooses indexes via cost estimates (selectivity, cardinality); wrong cardinality estimates cause catastrophic plan choices — the classic failure mode of cost-based optimization [ESTABLISHED]. Covering indexes (index-only scans) and partial indexes (predicate-qualified) are important tuning tools [ESTABLISHED].

## 4. Query Processing and Optimization

### 4.1 Execution

Query execution compiles relational algebra into physical operators: table scans, index scans, nested-loop joins, hash joins, merge joins, sort-merge aggregates, etc. The **volcano/cascades optimizer** searches the space of equivalent plans (via algebraic rewrite rules) and selects the minimum estimated cost plan, where cost = estimated I/O + CPU [ESTABLISHED]. Join order is the dominant factor: for $n$ relations the naive space is $n!$ orders; dynamic programming (Selinger-style) finds optimal orders in $O(3^n)$ for left-deep trees [ESTABLISHED].

### 4.2 Key Optimizations

- **Pushdown:** selection and projection pushed toward scans to reduce intermediate data [ESTABLISHED].
- **Join algorithms:** nested loops for small inputs, hash join for equijoins on large inputs (build/probe), merge join when inputs sorted [ESTABLISHED].
- **Statistics:** histograms, most-common-values lists, and distinct-count estimates drive selectivity [ESTABLISHED].
- **Materialized views:** precomputed query results refreshed incrementally [ESTABLISHED].

## 5. Transactions and ACID

### 5.1 The Transaction Model

A **transaction** is a sequence of operations executed as a single logical unit [ESTABLISHED]. ACID:

- **Atomicity:** all operations commit or none do — implemented via undo logging / rollback.
- **Consistency:** transactions preserve database constraints — the DBMS guarantees constraints hold at commit; "consistency" here means constraint preservation, not application-level invariants.
- **Isolation:** concurrent transactions do not interfere — formally defined by schedules and serializability.
- **Durability:** committed transactions survive failures — via WAL, checkpoints, and replication.

### 5.2 Serializability and Isolation Levels

A **schedule** is an interleaving of transaction operations; it is **serializable** if equivalent to some serial schedule [ESTABLISHED]. Strict serializability is expensive; SQL defines weaker **isolation levels** via phenomena they prevent [ESTABLISHED]:

| Level | Dirty read | Non-repeatable read | Phantom | Write skew |
|---|---|---|---|---|
| Read Uncommitted | allowed | allowed | allowed | allowed |
| Read Committed | prevented | allowed | allowed | allowed |
| Repeatable Read | prevented | prevented | allowed* | allowed |
| Serializable | prevented | prevented | prevented | prevented |

(*Postgres's Repeatable Read actually prevents phantoms via SI; implementations differ.) **Write skew** — two transactions reading overlapping data and writing disjoint rows violating a constraint — survives Repeatable Read under snapshot isolation and motivates serializable snapshot isolation (SSI) [ESTABLISHED].

### 5.3 Concurrency Control

- **Two-phase locking (2PL):** transactions acquire locks (shared/exclusive) in a growing phase then release in a shrinking phase; guarantees serializability but suffers deadlock (resolved by deadlock detection + victim abort) and blocking [ESTABLISHED].
- **Multiversion concurrency control (MVCC):** each update creates a new tuple version; readers see a consistent snapshot; writers don't block readers; Postgres, MySQL/InnoDB, Oracle implement MVCC; index maintenance for dead tuples (vacuum) is required [ESTABLISHED].
- **Timestamp ordering and optimistic concurrency control** are alternatives; OCC validates at commit and aborts on conflict — efficient when conflicts are rare [ESTABLISHED].

### 5.4 Recovery

WAL enables **ARIES-style recovery**: analysis (find last checkpoint and active transactions), redo (replay logged updates), undo (rollback incomplete transactions) [ESTABLISHED]. Checkpoints bound recovery time; group commit batches WAL flushes for throughput [ESTABLISHED].

## 6. From Single-Node to Distributed

Single-node ACID does not directly scale. Distributed databases face partition tolerance, replication lag, and consensus (Chapter 83; AIIS-17-083); systems respond with BASE semantics, eventual consistency, or NewSQL approaches (Spanner, CockroachDB) that preserve serializability via consensus-backed timestamps [ESTABLISHED]. The CAP theorem (Chapter 83) formalizes the trade-off between consistency and availability under partition [ESTABLISHED].

## 7. Worked Examples: Normalization, Joins, and Transactions

### 7.1 Normalization Example

Consider an `ENROLLMENT` relation with attributes (StudentID, StudentName, CourseID, CourseName, Instructor, Grade). Functional dependencies: StudentID → StudentName; CourseID → CourseName, Instructor; (StudentID, CourseID) → Grade. The relation is in 1NF but not 2NF/3NF because StudentName depends only on part of the key and CourseName/Instructor depend transitively on CourseID [ESTABLISHED]. Decomposition yields:

- `STUDENT(StudentID, StudentName)`
- `COURSE(CourseID, CourseName, Instructor)`
- `ENROLLMENT(StudentID, CourseID, Grade)`

This preserves all information (lossless join) and eliminates update anomalies: changing an instructor's name requires one update in `COURSE` rather than every enrollment row [ESTABLISHED]. The cost: queries now require joins; denormalization may be justified for read-heavy workloads [ESTABLISHED].

### 7.2 Join Processing

For $R \bowtie_{R.a = S.b} S$ with $|R| = 10^6$, $|S| = 10^5$: nested-loop join is $O(|R| \times |S|) = 10^{11}$ comparisons — infeasible. Hash join builds a hash table on the smaller relation ($O(|S|)$) then probes with each $R$ tuple ($O(|R|)$): ~$1.1 \times 10^6$ operations plus hashing overhead — three orders of magnitude faster [ESTABLISHED]. Merge join requires sorted inputs ($O(|R| \log |R| + |S| \log |S|)$ to sort, then $O(|R| + |S|)$ merge) and excels when inputs are already sorted or indexes provide order [ESTABLISHED]. The optimizer chooses based on cardinality estimates; wrong estimates flip the choice catastrophically [ESTABLISHED].

### 7.3 Transaction Schedule Example

Transactions $T_1$: read X, write X; $T_2$: read X, write X. Serializable schedules interleave operations preserving equivalent serial order; non-serializable schedules produce anomalies:

- **Dirty read:** $T_2$ reads X after $T_1$ writes but before $T_1$ commits; if $T_1$ aborts, $T_2$ has read phantom data.
- **Non-repeatable read:** $T_1$ reads X, $T_2$ writes X and commits, $T_1$ reads X again — sees different values.
- **Phantom:** $T_1$ queries "accounts with balance > 100", $T_2$ inserts a qualifying row and commits, $T_1$ repeats query — new row appears.
- **Write skew:** $T_1$ reads on-call doctors A and B, decides A can go off; $T_2$ concurrently reads A and B, decides B can go off; both commit — zero doctors on call, violating the invariant [ESTABLISHED].

Isolation levels prevent these phenomena with increasing cost; serializable snapshot isolation (SSI) detects dangerous structures (rw-antidependencies) and aborts to preserve serializability without full locking [ESTABLISHED].

### 7.4 ACID in Practice

Real systems weaken ACID selectively: read committed is the SQL default in most databases (dirty reads prevented, others allowed); Postgres defaults to read committed with MVCC; serializable isolation is available but rarely default due to abort rates [ESTABLISHED]. The practical guidance: use the weakest isolation that preserves correctness for the workload; enforce critical invariants with serializable transactions or application-level checks [ESTABLISHED].

## 8. Advanced SQL and Practical Database Engineering

### 8.1 Advanced Query Features

Modern SQL extends the relational core significantly [ESTABLISHED]:

- **Window functions:** `ROW_NUMBER()`, `RANK()`, `LAG()`, `LEAD()`, running totals — compute across row partitions without self-joins.
- **Recursive CTEs:** `WITH RECURSIVE` enables graph traversal, hierarchical queries, and iterative computation within SQL.
- **JSON support:** `JSONB` (Postgres), `JSON` types with path queries (`->`, `->>`, `jsonb_path_query`) — semi-structured data in relational stores.
- **Temporal tables:** system-versioned and application-versioned tables track history automatically (SQL:2011).
- **Full-text search:** `tsvector`/`tsquery` in Postgres; proprietary extensions elsewhere — bridging to IR (Chapter 16).
- **Analytic extensions:** `PERCENTILE_CONT`, `CUME_DIST`, `NTILE` for statistical queries.

These features blur the line between OLTP and OLAP, enabling hybrid workloads in a single system [EMERGING].

### 8.2 Schema Design Patterns

Practical schema design goes beyond normalization [ESTABLISHED]:

- **Polymorphic associations:** single table referencing multiple entity types (via type+id columns) — flexible but weakly constrained.
- **Entity-attribute-value (EAV):** sparse attributes in rows; flexible but query-hostile.
- **Class table inheritance:** separate tables per subtype with shared base — balances normalization and type safety.
- **JSON escape hatch:** store variable attributes in JSONB when relational modeling is impractical.
- **Materialized views:** precomputed query results for expensive aggregations.

The art is choosing the right pattern per access pattern; no single schema serves all queries well [ESTABLISHED].

### 8.3 Database Engineering Practices

Operational excellence requires: capacity planning (storage growth, connection limits), backup and recovery testing (backups are useless if untested), monitoring (slow query logs, lock waits, replication lag), connection pooling (PgBouncer, proxies), and upgrade management [ESTABLISHED]. The "database as a service" trend shifts ops burden to providers but doesn't eliminate the need for schema design, query tuning, and capacity planning [ESTABLISHED].

### 8.4 Anti-Patterns

Common database anti-patterns [ESTABLISHED]: storing everything in one giant table; using EAV for everything; ignoring indexes until performance dies; N+1 query problems in application code; storing files in the database (usually wrong); and treating the database as a dumb store when constraints and transactions would help [ESTABLISHED].

## 9. Database Theory and Formal Foundations

### 9.1 Dependency Theory

Functional dependencies (FDs) are the foundation of normalization, but database theory includes richer dependency classes [ESTABLISHED]:

- **Multivalued dependencies (MVDs):** $X \twoheadrightarrow Y$ means for each X value, Y values are independent of remaining attributes — causes 4NF violations.
- **Join dependencies (JDs):** constraints on how relations decompose and recompose — cause 5NF violations.
- **Inclusion dependencies (INDs):** foreign-key-like constraints between relations.
- **Tuple-generating dependencies (TGDs) and equality-generating dependencies (EGDs):** used in data exchange and data integration theory.

Dependency theory provides formal tools for reasoning about redundancy, decomposition, and constraint enforcement [ESTABLISHED].

### 9.2 Query Languages and Expressiveness

Relational algebra and calculus are equivalent in expressive power (Codd's theorem) [ESTABLISHED]. SQL adds recursion (via CTEs), aggregates, and NULL semantics — extensions beyond pure relational algebra [ESTABLISHED]. Datalog provides a logic-based query language with well-defined semantics; it underlies many modern systems (Soufflé, LogicBlox, Dremio) [ESTABLISHED]. The expressive power of query languages affects what can be computed efficiently — certain queries are inherently expensive regardless of optimization [ESTABLISHED].

### 9.3 Complexity of Query Processing

Join processing is NP-complete in general: finding optimal join orders is exponential in the number of relations [ESTABLISHED]. Practical optimizers use heuristics (greedy join ordering, dynamic programming for small inputs) and statistics to find good-enough plans [ESTABLISHED]. The gap between theoretical optimality and practical performance is bridged by experience and tuning [ESTABLISHED].

### 9.4 NULL and Three-Valued Logic

SQL's NULL represents unknown/missing; three-valued logic (TRUE, FALSE, UNKNOWN) governs predicates involving NULLs [ESTABLISHED]. This creates subtleties: `NULL = NULL` is UNKNOWN (not TRUE), `NOT NULL` is UNKNOWN, and `WHERE` clauses filter out UNKNOWN rows [ESTABLISHED]. The semantics are mathematically consistent but frequently surprising; many bugs stem from misunderstanding NULL behavior [ESTABLISHED]. Alternatives: explicit missing-value indicators, four-valued logic, or treating NULL as a value (which SQL does for UNIQUE constraints but not for comparisons) [CONTESTED].

## 10. Database Theory in Practice: Design Trade-offs

### 10.1 The Normalization Trade-off

Normalization eliminates redundancy and anomalies but increases join complexity and read cost [ESTABLISHED]. In practice, designers often denormalize selectively: precomputed aggregates, redundant attributes for read performance, and wide tables for OLTP simplicity [ESTABLISHED]. The decision depends on workload: write-heavy systems favor normalization; read-heavy reporting favors denormalization [ESTABLISHED].

### 10.2 Constraint Enforcement Levels

Constraints can be enforced at different levels: database constraints (NOT NULL, CHECK, FK), application validation, or both [ESTABLISHED]. Database constraints are authoritative and consistent; application validation offers flexibility but risks inconsistency [ESTABLISHED]. Best practice: enforce invariants in the database where possible, use application logic for business rules that change frequently [ESTABLISHED].

### 10.3 The Role of Defaults and Conventions

Database systems rely on conventions: naming standards, default values, audit columns (created_at, updated_by), soft deletes vs. hard deletes, and surrogate vs. natural keys [ESTABLISHED]. These conventions are not enforced by the DBMS but are essential for maintainability — they constitute the "social contract" of the schema [ESTABLISHED].

## 11. Limitations and Open Problems

1. **Impedance mismatch:** tabular relations vs. real-world nested, graph, and document structures — addressed by extensions (JSON, graph types) and specialized systems (Chapter 82; AIIS-17-082) [ESTABLISHED].
2. **Optimizer fragility:** cost models fail on correlated data, skew, and novel query shapes; learned cardinality estimation is an active area [EMERGING].
3. **Schema rigidity:** evolving schemas and schemaless needs drove NoSQL; the pendulum swings back with schema-on-read plus validation layers [ESTABLISHED].
4. **Serializability cost:** strict isolation reduces throughput; application-level invariants (e.g., account balances) often need serializable guarantees or careful design [ESTABLISHED].
5. **Multi-tenancy and cloud economics:** noisy neighbors, storage/compute separation, and consumption pricing reshape DBMS design [ESTABLISHED].

## 12. Conclusion and Synthesis

The relational model's enduring contribution is the separation of logical data semantics from physical implementation, expressed through declarative algebra and SQL, protected by constraints and ACID transactions. Normalization theory provides a principled answer to redundancy; isolation levels formalize the consistency–concurrency trade-off; and indexing/optimization make it fast. These foundations define the baseline for every system in Chapters 82–85 (AIIS-17-082–085).

## Cross-References

- Chapter 82 (Database Architectures; AIIS-17-082) — row/columnar/document/KV/graph/vector storage models
- Chapter 83 (Distributed Databases; AIIS-17-083) — replication, partitioning, CAP, consensus
- Chapter 84 (Data Engineering; AIIS-17-084) — ETL, lakes, warehouses built on these primitives
- Chapter 6 (Linear Algebra and Multidimensional Math; AIIS-02-006) — vector operations underlying vector indexes
- Chapter 48 (Knowledge Graphs; AIIS-09-048) — graph models complementing relational storage
- Chapter 61 (Data Foundations and Lifecycle; AIIS-13-061) — data quality and governance above the storage layer

## References / Further Reading

- Codd, E. F. (1970). A relational model of data for large shared data banks. *Communications of the ACM*, 13(6), 377–387.
- Date, C. J. (2004). *An Introduction to Database Systems* (8th ed.). Addison-Wesley.
- Silberschatz, A., Korth, H. F., & Sudarshan, S. *Database System Concepts* (latest ed.). McGraw-Hill.
- Gray, J., & Reuter, A. (1993). *Transaction Processing: Concepts and Techniques*. Morgan Kaufmann.
- Bernstein, P. A., Hadzilacos, V., & Goodman, N. (1987). *Concurrency Control and Recovery in Database Systems*. Addison-Wesley.
- Abadi, D. J., et al. (2012). Consistency in modern distributed database system design. *IEEE Computer*, 45(2), 37–46.
- Helland, P. (2016). Life beyond distributed transactions. *CIDR '16*.
- Selinger, P. G., et al. (1979). Access path selection in a relational database management system. *SIGMOD '79*.
- O'Neil, P. E. (1994). A log-structured merge algorithm for database storage. (Foundation of LSM-trees.)
- ANSI/ISO SQL standard (SQL:2016 and later revisions).
