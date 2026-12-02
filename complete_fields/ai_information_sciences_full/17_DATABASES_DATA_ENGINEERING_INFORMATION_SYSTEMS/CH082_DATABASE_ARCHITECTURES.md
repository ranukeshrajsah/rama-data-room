---
domain_id: AIIS-17-082
title: "Database Architectures: From Relational to Columnar, Document, Graph, and Vector Stores"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [database architectures, row store, columnar store, OLAP, document database, key-value store, graph database, time-series database, spatial database, vector database, multimodel]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/17_DATABASES_DATA_ENGINEERING_INFORMATION_SYSTEMS/CH082_DATABASE_ARCHITECTURES.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Database Architectures: From Relational to Columnar, Document, Graph, and Vector Stores

## Abstract

The relational model of Chapter 81 (AIIS-17-081) is one point in a design space of storage and query architectures, each optimizing different access patterns: row stores for transactional point access, columnar stores for analytical scans, document stores for nested semi-structured data, key-value stores for partition-tolerant lookup, graph stores for relationship traversal, time-series and spatial stores for specialized data, and vector stores for similarity search over embeddings. This chapter formalizes each architecture's data model, storage layout, indexing strategy, query capabilities, consistency model, representative systems, and workload fit; then analyzes the trade-offs — schema flexibility vs. integrity, read vs. write optimization, specialized vs. general-purpose — and the convergence trend toward multimodel and lakehouse architectures that combine several models over shared storage.

## Keywords

database architecture, row-oriented storage, columnar storage, OLAP, document database, key-value store, graph database, time-series database, vector database, multimodel database, lakehouse

## 1. The Architecture Design Space

Database architectures differ along orthogonal axes [ESTABLISHED]:

- **Data model:** relational tables, documents, key-value pairs, graphs, tensors/vectors, time-series, geospatial features.
- **Storage layout:** row-major (tuple-at-a-time) vs. column-major (attribute-at-a-time); hybrid formats (Parquet stores columnar chunks within row groups).
- **Query paradigm:** declarative SQL, key lookup, document query languages, graph traversal (Cypher, Gremlin, GQL), vector similarity.
- **Consistency model:** ACID vs. BASE (basically available, soft state, eventually consistent) — though modern systems blur this boundary (Chapter 83; AIIS-17-083).
- **Scaling axis:** vertical vs. horizontal (sharding/partitioning); shared-nothing vs. shared-storage.

The workload drives the choice: OLTP favors row stores and ACID; OLAP favors columnar scans and compression; graph workloads favor adjacency-indexed traversal; AI workloads favor vector indexes [ESTABLISHED].

## 2. Row-Oriented Relational Stores (OLTP)

Row stores keep all attributes of a tuple contiguous, optimizing for workloads that read or update whole records [ESTABLISHED]. B+ tree indexes (Chapter 81) support point lookups and range scans; buffer pools cache hot pages; MVCC provides snapshot reads. Representative systems: PostgreSQL, MySQL/InnoDB, SQL Server, Oracle [ESTABLISHED].

Trade-offs [ESTABLISHED]: excellent for transactional CRUD and small-range scans; poor for aggregations over many rows because each row fetch reads all columns (I/O amplification). Columnar projection reduces this, which is why analytical queries historically moved to separate warehouses.

## 3. Columnar Stores (OLAP)

Column stores store each attribute contiguously, enabling vectorized scans over only needed columns, run-length/dictionary encoding, and zone maps (min/max per block) for predicate skipping [ESTABLISHED]. Modern columnar engines — Vertica, MonetDB, Vectorwise, ClickHouse, and cloud warehouses (BigQuery, Redshift, Snowflake) — achieve orders-of-magnitude speedups on analytical queries because aggregation reads narrow column slices [ESTABLISHED].

### 3.1 Vectorized and MPP Execution

Columnar layouts enable **vectorized execution** (SIMD over column chunks) and **massively parallel processing** (MPP) across nodes [ESTABLISHED]. Compression is a first-class citizen: dictionary encoding for low-cardinality strings, bit-packing for integers, delta encoding for sorted columns routinely yield 5–20× compression [ESTABLISHED].

### 3.2 OLTP vs. OLAP Convergence

Hybrid row/column formats (e.g., DuckDB's columnar engine for OLAP on a single node; HyPer's adaptive storage; Snowflake's micro-partitions) blur the boundary [EMERGING]. OLTP systems increasingly add columnar projections for analytics (SQL Server columnstore indexes), and OLAP systems add update/delete support [ESTABLISHED].

## 4. Document Databases

Document stores (MongoDB, Couchbase, Firestore, Cosmos DB document API) organize data as self-describing JSON/BSON/JSONB documents with nested structures [ESTABLISHED]. Queries use document query languages with path expressions; indexes can be on fields, arrays, or full text [ESTABLISHED].

- **Strengths:** schema flexibility (schemaless or schema-on-read), natural mapping for nested/aggregate data, horizontal scaling via sharding on a partition key [ESTABLISHED].
- **Weaknesses:** no universal relational algebra; joins are limited or client-side; multi-document transactions are costlier; data integrity enforcement is application-level unless schema validation is added [ESTABLISHED].
- **Consistency:** BASE defaults with tunable consistency (MongoDB offers snapshot and majority-committed reads; multi-document ACID transactions exist but are more expensive) [ESTABLISHED].

Document databases emerged from the "impedance mismatch" critique (Chapter 81) and dominate use cases with polymorphic, evolving, or deeply nested data [ESTABLISHED].

## 5. Key-Value and Wide-Column Stores

**Key-value stores** (Redis, DynamoDB KV mode, etcd) expose get/put/delete by opaque key — minimal semantics, maximal scalability [ESTABLISHED]. Used for caching, sessions, coordination (etcd's Raft-backed KV for Kubernetes), and as building blocks [ESTABLISHED].

**Wide-column stores** (Cassandra, HBase, ScyllaDB, Bigtable) organize data as rows keyed by partition key, each row holding sparse sorted column families [ESTABLISHED]. They offer tunable consistency per operation (e.g., Cassandra's ONE/QUORUM/ALL), linear scalability, and high write throughput; the Bigtable model (Chang et al., 2006) underpins Google's infrastructure and inspired HBase, Cassandra, and BigQuery storage [ESTABLISHED]. Query capability is limited to key-range and column scans per partition — joins and ad hoc queries are out of scope [ESTABLISHED].

## 6. Graph Databases and Graph Processing

**Property graph databases** (Neo4j, TigerGraph, Amazon Neptune) store nodes and edges with properties; query languages (Cypher, Gremlin, GQL) express pattern matching and traversal [ESTABLISHED]. Indexes include adjacency indexes for O(1) neighbor access — making multi-hop traversals vastly faster than relational self-joins [ESTABLISHED].

**Use cases:** fraud rings, recommendation paths, knowledge graphs, network analysis [ESTABLISHED].

**Alternatives:** RDF triple stores (Chapter 48; AIIS-09-048) for semantic-web graphs queried via SPARQL; graph processing frameworks (Pregel-style bulk synchronous computation — Giraph, GraphX) for analytics rather than transactional queries [ESTABLISHED]. Graph databases are weaker at global aggregations and tabular analytics — a multimodel or hybrid deployment is common [ESTABLISHED].

## 7. Specialized Stores

### 7.1 Time-Series Databases

Time-series stores (InfluxDB, TimescaleDB, QuestDB, Prometheus TSDB) optimize for append-only timestamped data: time-partitioned compression, downsampling (retention policies, continuous aggregates), and time-range queries [ESTABLISHED]. Underlying storage is often columnar or LSM; the value-add is temporal semantics and specialized functions (windowing, interpolation) [ESTABLISHED]. IoT, metrics, and financial tick data are canonical workloads [ESTABLISHED].

### 7.2 Spatial and Geospatial Databases

Spatial extensions (PostGIS, Oracle Spatial) and specialized engines (Tile38, MobilityDB) store geometries with R-tree or GiST indexes and support spatial predicates (intersects, within, distance) [ESTABLISHED]. Applications: logistics, GIS, location-based services [ESTABLISHED].

### 7.3 Vector Databases

Vector stores (Pinecone, Weaviate, Qdrant, Milvus, pgvector, Vespa) store high-dimensional embeddings and serve approximate nearest-neighbor search with HNSW/IVF-PQ indexes (Chapter 78; AIIS-16-078) [ESTABLISHED]. They typically add metadata filtering (pre/post-filtering of ANN results) and hybrid lexical+vector search; they are the retrieval substrate for RAG systems (Chapter 80; AIIS-16-080) [ESTABLISHED]. Consistency and update semantics are simpler than transactional stores; freshness is managed by re-embedding pipelines [ESTABLISHED].

### 7.4 Search Engines as Databases

Lucene/Elasticsearch/OpenSearch blur the database boundary: inverted indexes + columnar doc-values + vector indexes in one system, offering full-text, faceted, and vector retrieval with REST APIs [ESTABLISHED]. They are now routinely used as primary stores for search-centric applications [ESTABLISHED].

## 8. Multimodel and Convergent Architectures

**Multimodel databases** (ArangoDB, OrientDB, Cosmos DB, Fauna, SurrealDB) support multiple models — document, graph, KV, relational — in one engine with a unified query layer [EMERGING]. **Lakehouse** (Chapter 84; AIIS-17-084) adds ACID transactions and indexing over open table formats (Iceberg, Delta, Hudi) on data lakes, converging warehouse and lake [EMERGING]. **HTAP** systems (TiDB, SingleStore, hybrid Postgres+columnar) serve transactional and analytical workloads on one store [EMERGING]. The long-run trend: specialized engines persist where workloads differ radically; general-purpose engines absorb adjacent capabilities via extensions [ESTABLISHED].

## 9. Comparative Analysis

| Architecture | Model | Strength | Weakness | Consistency default |
|---|---|---|---|---|
| Row store (OLTP) | relational | ACID, point access | poor analytics | strong |
| Columnar (OLAP) | relational/column | scans, compression | updates costly | varies (snapshot) |
| Document | JSON-like | schema flexibility | joins/integrity weak | tunable BASE |
| Key-value | opaque pairs | speed, scale | minimal query power | tunable |
| Wide-column | sparse sorted cols | write throughput | limited querying | tunable |
| Graph | nodes+edges | traversal | global analytics weak | varies |
| Time-series | timestamped points | temporal ops | narrow scope | varies |
| Vector | embeddings | ANN similarity | freshness, exactness | eventual |
| Search engine | inverted+vector | hybrid retrieval | secondary store role | eventual |

## 10. Choosing an Architecture: Decision Framework and Case Patterns

Architecture selection is a multi-criteria decision [ESTABLISHED]. The dominant factors, in rough order of importance:

1. **Access pattern:** point lookups → KV/row store; range scans/aggregations → columnar; relationship traversal → graph; similarity → vector; text search → inverted index.
2. **Consistency requirement:** financial/ledger → ACID row store or NewSQL; feed/social → tunable/eventual; caching → KV with TTL.
3. **Data shape:** tabular → relational/columnar; nested variable → document; sparse wide → wide-column; entities+relations → graph.
4. **Scale and cost:** petabyte analytics → cloud columnar/lakehouse; high-write streams → LSM/wide-column; sub-ms lookups → in-memory KV.
5. **Team expertise and ecosystem:** Postgres's extensibility (JSON, PostGIS, pgvector, full-text) often beats specialized tools for mid-scale needs [ESTABLISHED].

### 10.1 Case Patterns

- **E-commerce:** OLTP row store for orders/inventory (ACID critical), Elasticsearch/OpenSearch for product search, columnar warehouse for analytics, Redis for cart/session cache, graph for recommendations — polyglot persistence is the norm [ESTABLISHED].
- **IoT/telemetry:** time-series DB for sensor data, Kafka for streaming ingestion, columnar store for analytics, KV for device state [ESTABLISHED].
- **Content platform:** document DB for user-generated content, search engine for discovery, object storage for media, vector DB for semantic features [ESTABLISHED].
- **Knowledge/RAG application:** vector DB or search engine for retrieval, document store for source content, relational DB for users/permissions, graph DB for entity relationships [ESTABLISHED].
- **Financial ledger:** NewSQL (Spanner/CockroachDB) or carefully designed relational with serializable isolation; append-only event sourcing for audit [ESTABLISHED].

### 10.2 When NOT to Specialize

Specialized stores add operational cost; the default should be the simplest architecture meeting requirements [ESTABLISHED]. PostgreSQL alone handles relational, JSON, full-text, vector (pgvector), spatial (PostGIS), and time-series workloads adequately for many applications — specialization is justified when requirements exceed what extensions provide [ESTABLISHED]. Similarly, "we need a graph database" often means "we need recursive CTEs" or "we need a materialized path column" [ESTABLISHED].

## 11. Storage Engine Internals

### 11.1 Row Store Internals

Row stores organize data in pages (typically 8KB): page header, slot directory, tuple data. Tuples may span pages (overflow pages for large values). Free space is managed per page; HOT updates (Heap-Only-Tuple) in Postgres avoid index updates when indexed columns don't change [ESTABLISHED]. Buffer pools cache pages; WAL ensures durability; checkpoints bound recovery time [ESTABLISHED]. The row layout optimizes for "read whole tuple" — the common transactional pattern [ESTABLISHED].

### 11.2 Columnar Store Internals

Column stores organize data in column chunks with compression: dictionary encoding (map values to integer codes), run-length encoding (repeated values), bit-packing (small integers), delta encoding (sorted sequences), and frame-of-reference [ESTABLISHED]. Zone maps (min/max per block) enable predicate skipping — scanning only blocks that might contain matching values [ESTABLISHED]. Vectorized execution processes column chunks with SIMD instructions; late materialization defers row reconstruction until needed [ESTABLISHED]. Compression ratios of 5–20× are typical, enabling larger-than-memory analytics [ESTABLISHED].

### 11.3 LSM-Tree Internals

LSM-trees (LevelDB, RocksDB, Cassandra, HBase) optimize writes: incoming writes go to an in-memory memtable (sorted), flush to immutable sorted runs (SSTables) on disk, and background compaction merges runs [ESTABLISHED]. Levels have size ratios (e.g., 10×); leveled compaction bounds read amplification; tiered compaction optimizes write throughput [ESTABLISHED]. Reads check memtable, then each level — bloom filters skip levels that can't contain the key [ESTABLISHED]. Write amplification (each byte written multiple times during compaction) is the cost [ESTABLISHED].

### 11.4 Graph Store Internals

Property graph stores use adjacency indexes (node → edges) for O(1) neighbor access; index-free adjacency (pointers in records) avoids index lookups during traversal [ESTABLISHED]. Traversal queries walk edges without joins; label indexes and full-text indexes support filtering [ESTABLISHED]. For very large graphs, bulk processing frameworks (Pregel, GraphX) use vertex-centric computation rather than transactional stores [ESTABLISHED].

### 11.5 Vector Store Internals

Vector stores organize embeddings for ANN search: HNSW graphs (Section 3.1 of Chapter 78), IVF inverted file indexes, or hybrid structures [ESTABLISHED]. Storage formats include raw float32/float16/int8 vectors, product-quantized codes, and binary hashes [ESTABLISHED]. Metadata indexes (filtering by attributes) are typically separate from vector indexes; pre-filtering (apply filters before ANN) vs. post-filtering (ANN then filter) trade recall for latency [ESTABLISHED].

## 12. The NoSQL Movement and Its Lessons

### 12.1 Origins and Context

The NoSQL movement (2009–2015) emerged from web-scale needs that relational databases handled poorly: massive write throughput, horizontal scaling, flexible schemas for rapidly evolving data, and high availability over strict consistency [HISTORICAL]. Key influences: Amazon Dynamo (2007), Google Bigtable (2006), and the CAP theorem's implications [HISTORICAL]. "NoSQL" originally meant "not only SQL" — systems that complemented rather than replaced relational databases [HISTORICAL].

### 12.2 The NoSQL Taxonomy

NoSQL systems were categorized by data model [ESTABLISHED]:

- **Key-value:** Dynamo, Redis, Riak — simplest model, maximum scalability.
- **Document:** MongoDB, CouchDB, Firestore — semi-structured documents.
- **Wide-column:** Cassandra, HBase, Bigtable — sparse column families.
- **Graph:** Neo4j, JanusGraph — relationship traversal.

Each category optimized different access patterns; none provided the relational algebra, ACID guarantees, or ad hoc querying of SQL systems [ESTABLISHED].

### 12.3 The NoSQL Trade-offs

NoSQL systems traded consistency for availability and partition tolerance (CAP) [ESTABLISHED]. They offered: horizontal scalability, flexible schemas, high write throughput, and simplified data models [ESTABLISHED]. They lacked: complex queries, joins, transactions (initially), integrity constraints, and standardized interfaces [ESTABLISHED]. Application developers had to handle consistency, relationships, and integrity that databases previously enforced [ESTABLISHED].

### 12.4 The NewSQL Response

NewSQL systems (Spanner, CockroachDB, VoltDB, MemSQL/SingleStore) attempted to combine NoSQL scalability with SQL's relational model and ACID guarantees [ESTABLISHED]. Key innovations: distributed consensus (Paxos/Raft), optimistic concurrency, partitioned transaction processing [ESTABLISHED]. They demonstrated that strong consistency and horizontal scale weren't mutually exclusive — with sufficient engineering investment [ESTABLISHED].

### 12.5 Lessons Learned

- **Polyglot persistence is normal:** most applications use multiple database types for different needs [ESTABLISHED].
- **Consistency is a choice, not a given:** applications must decide what consistency they need; databases provide options [ESTABLISHED].
- **Schema flexibility has costs:** schemaless doesn't mean structure-free; applications still need data modeling discipline [ESTABLISHED].
- **Operational complexity is real:** distributed systems require expertise; managed services reduce but don't eliminate this [ESTABLISHED].
- **The pendulum swings:** relational databases added JSON, full-text, and vector support; NoSQL added transactions and queries — convergence is ongoing [ESTABLISHED].

## 13. Convergence Trends and Future Directions

### 13.1 The Blurring Boundaries

Database architectures are converging: relational systems add JSON, vector, and graph capabilities; NoSQL systems add transactions and SQL; columnar engines add update support; vector DBs add metadata filtering and hybrid search [EMERGING]. The "one database for everything" vision persists but remains elusive — specialization survives where access patterns diverge sharply [ESTABLISHED].

### 13.2 AI-Native Storage

Vector stores and embedding indexes are the newest architecture, driven by AI retrieval needs (Chapter 78; AIIS-16-078) [EMERGING]. Future directions: learned indexes (models replacing B-trees), AI-optimized storage formats, and databases that natively support ML workloads (in-database training, vector operations) [EMERGING]. The boundary between database and ML system is dissolving [HYPOTHESIS].

### 13.3 Serverless and Disaggregated Storage

Cloud-native architectures separate storage and compute: object storage as the durable layer, stateless compute that scales independently [ESTABLISHED]. Serverless databases (Aurora Serverless, Snowflake) scale to zero and charge per use; disaggregated architectures (compute/storage separation) enable independent scaling [ESTABLISHED]. These trends reshape cost models and operational patterns [ESTABLISHED].

## 14. Special-Purpose and Emerging Architectures

### 14.1 NewSQL and HTAP

NewSQL systems (Spanner, CockroachDB, YugabyteDB, TiDB) combine relational models with distributed scalability and strong consistency via consensus-based replication [ESTABLISHED]. HTAP (Hybrid Transactional/Analytical Processing) systems serve both workloads on one store using techniques like columnar projections for analytics within row stores, or dual-format storage [EMERGING]. These blur the OLTP/OLAP boundary that motivated separate systems [EMERGING].

### 14.2 Immutable and Event-Sourced Stores

Event sourcing and immutable databases (Datomic, XTDB, EventStore) store state as append-only event logs rather than mutable records [ESTABLISHED]. Benefits: complete history, temporal queries, auditability, simpler replication; costs: storage growth, query complexity, and the need for projections [ESTABLISHED]. They suit domains where history matters — finance, healthcare, compliance [ESTABLISHED].

### 14.3 Embedded and Edge Databases

Embedded databases (SQLite, DuckDB, RocksDB embedded) run in-process without a server, ideal for edge devices, mobile apps, and local-first software [ESTABLISHED]. SQLite is arguably the most deployed database; DuckDB brings columnar OLAP to the edge [ESTABLISHED]. Local-first architectures sync embedded stores with cloud backends, trading immediate consistency for offline capability [EMERGING].

## 15. Limitations and Open Problems

1. **No free lunch:** each architecture optimizes a workload; polyglot persistence (multiple stores per application) increases operational complexity [ESTABLISHED].
2. **Consistency–latency–partition trilemma** persists; CAP formalizes the partition-time choice [ESTABLISHED].
3. **Schema evolution** across heterogeneous stores lacks unified tooling [ESTABLISHED].
4. **Vector freshness and hybrid consistency:** keeping vector indexes synchronized with source-of-truth data is an unsolved pipeline problem [EMERGING].
5. **Cost of specialization:** operating N database technologies multiplies skill, monitoring, and backup burdens [ESTABLISHED].

## 16. Conclusion and Synthesis

Database architecture is workload-driven engineering: row stores for transactions, columnar for analytics, document/KV for flexibility and scale, graph for relationships, specialized stores for time, space, and vectors. The historical arc — from the relational near-monopoly through the NoSQL diversification — is converging toward multimodel and lakehouse unification, but specialization remains justified wherever access patterns diverge sharply. These architectures supply the storage primitives that data engineering (Chapter 84; AIIS-17-084) orchestrates into pipelines and that information systems (Chapter 85; AIIS-17-085) expose to users.

## Cross-References

- Chapter 81 (Database Foundations and ACID; AIIS-17-081) — relational model, transactions, SQL
- Chapter 83 (Distributed Databases; AIIS-17-083) — replication, partitioning, CAP, consensus
- Chapter 84 (Data Engineering; AIIS-17-084) — lakes, warehouses, lakehouse
- Chapter 78 (Neural and Semantic IR; AIIS-16-078) — ANN indexes underlying vector stores
- Chapter 48 (Knowledge Graphs; AIIS-09-048) — semantic graph models
- Chapter 61 (Data Foundations and Lifecycle; AIIS-13-061) — data models and lifecycle

## References / Further Reading

- Chang, F., et al. (2006). Bigtable: A distributed storage system for structured data. *OSDI '06*.
- DeCandia, G., et al. (2007). Dynamo: Amazon's highly available key-value store. *SOSP '07*.
- Stonebraker, M., et al. (2005). C-Store: A column-oriented DBMS. *VLDB '05*.
- Abadi, D., et al. (2008). Column-stores vs. row-stores: How do they perform in different workloads? *SIGMOD '08*.
- Angles, R., et al. (2018). Foundations of modern graph processing. *ACM Computing Surveys*, 50(5).
- Robinson, I., Webber, J., & Eifrem, E. (2015). *Graph Databases* (2nd ed.). O'Reilly.
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly — canonical survey of storage engines.
- Helland, P. (2011). Life beyond distributed transactions: an apostate's opinion. *CIDR '11*.
- Armbrust, M., et al. (2021). Lakehouse: A new generation of open platforms that unify data warehousing and advanced analytics. *CIDR '21*.
- Moniruzzaman, A., & Hossain, S. A. (2013). NoSQL database: New era of databases for big data analytics. *IJCSIT*, 5(6).
