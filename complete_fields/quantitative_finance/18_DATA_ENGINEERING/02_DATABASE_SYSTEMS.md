---
title: "02 — Database Systems for Financial Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/02_DATABASE_SYSTEMS.md
document_type: document
last_reviewed: 2026-11-30
normalization: "organizing data to eliminate redundancy — Boyce–Codd normal form (BCNF) for most cases. **Denormalization:** intentionally duplicating data for query performance — common in data warehouses."
---
# 02 — Database Systems for Financial Data

## 2.1 Database taxonomy

Financial data systems span a spectrum of database technologies, each optimized for different access patterns:

- **Relational (SQL):** structured data, ACID transactions, complex queries — reference data, positions, trades, P&L.
- **Time-series databases:** optimized for timestamped data — market data, prices, sensor-like feeds.
- **Columnar/analytical:** optimized for aggregations and scans — risk reports, backtests, historical analysis.
- **NoSQL/document:** flexible schemas, high write throughput — logs, events, semi-structured data.
- **Graph:** relationship-heavy queries — counterparty networks, instrument hierarchies, fraud detection.
- **In-memory:** ultra-low latency — real-time pricing, risk calculations.



## 2.2 Relational databases (SQL)

### 2.2.1 Core concepts

Relational databases organize data into tables with rows and columns, enforced by **ACID** properties:

- **Atomicity:** transactions are all-or-nothing.
- **Consistency:** constraints (foreign keys, check constraints) are always satisfied.
- **Isolation:** concurrent transactions don't interfere.
- **Durability:** committed transactions survive crashes.

**Normalization:** organizing data to eliminate redundancy — Boyce–Codd normal form (BCNF) for most cases. **Denormalization:** intentionally duplicating data for query performance — common in data warehouses.

### 2.2.2 SQL for financial data

Reference data (instruments, counterparties, calendars) is typically relational. Example schema:

```sql
CREATE TABLE instruments (
    instrument_id VARCHAR(20) PRIMARY KEY,
    ticker VARCHAR(10),
    exchange VARCHAR(10),
    asset_class VARCHAR(20),
    currency VARCHAR(3),
    sector VARCHAR(50)
);

CREATE TABLE trades (
    trade_id BIGINT PRIMARY KEY,
    instrument_id VARCHAR(20) REFERENCES instruments(instrument_id),
    trade_date DATE NOT NULL,
    quantity DECIMAL(18,6),
    price DECIMAL(18,6),
    side VARCHAR(4) CHECK (side IN ('BUY','SELL')),
    counterparty_id VARCHAR(20)
);
```

**Indexing:** B-tree indexes on primary keys and foreign keys; composite indexes for common query patterns; partial indexes for filtered queries.

### 2.2.3 PostgreSQL vs. MySQL vs. SQL Server

- **PostgreSQL:** open-source, extensible (JSON, arrays, custom types), strong ACID, good for both OLTP and OLAP (with extensions like TimescaleDB, Citus).
- **MySQL:** open-source, fast reads, weaker consistency options (MyISAM vs. InnoDB).
- **SQL Server:** commercial, strong Windows integration, good for enterprise.
- **Oracle:** commercial, powerful but expensive, complex licensing.

**In finance:** PostgreSQL is the most common open-source choice for operational databases; Oracle/SQL Server for enterprise legacy systems.

## 2.3 Time-series databases

Time-series databases optimize for timestamped data — the dominant pattern in finance (market data, prices, IoT-like feeds).

### 2.3.1 InfluxDB

- **Model:** measurements (tables), tags (indexed dimensions), fields (values), timestamps.
- **Retention policies:** automatic data lifecycle management — hot/warm/cold tiers.
- **Query language:** InfluxQL (SQL-like) or Flux (functional).
- **Use cases:** IoT, metrics, market data.

**Example:**
```flux
from(bucket: "market-data")
  |> range(start: -1h)
  |> filter(fn: (r) => r._measurement == "trades")
  |> filter(fn: (r) => r.symbol == "AAPL")
```

### 2.3.2 TimescaleDB

PostgreSQL extension that adds time-series optimization:

- **Hypertables:** automatically partitioned by time — transparent to SQL queries.
- **Compression:** columnar compression for historical data — 10-20x space savings.
- **Continuous aggregates:** materialized views for common aggregations.
- **Retention policies:** automatic data lifecycle management.

**Advantages:** full SQL compatibility, PostgreSQL ecosystem, ACID transactions, joins with relational data.

**In finance:** TimescaleDB is excellent for market data, IoT-like feeds, and any time-series data that benefits from SQL queries.

### 2.3.3 kdb+

The gold standard for financial time-series — used by major banks and hedge funds:

- **Columnar storage:** optimized for time-series scans.
- **q language:** array-oriented, concise, extremely fast.
- **Tick architecture:** specialized for tick data ingestion and querying.
- **In-memory:** ultra-low latency for real-time queries.

**Example q query:**
```q
select avg price by 5 xbar time.minute from trades where sym=`AAPL
```

**Trade-offs:** proprietary, expensive, steep learning curve, limited ecosystem.

### 2.3.4 ClickHouse

Columnar OLAP database with time-series optimizations:

- **Columnar storage:** 10-100x faster aggregations than row stores.
- **Compression:** high compression ratios for repetitive data.
- **Real-time ingestion:** Kafka integration, materialized views.
- **Distributed:** scales horizontally across nodes.

**In finance:** ClickHouse is excellent for analytical queries on market data, backtests, and risk reports.

## 2.4 Columnar formats and OLAP

### 2.4.1 Parquet

Apache Parquet is the dominant columnar file format for data lakes:

- **Columnar storage:** stores data by column — efficient for column scans.
- **Compression:** Snappy, Gzip, Zstd — high compression ratios.
- **Predicate pushdown:** filter at the file level — skip irrelevant row groups.
- **Ecosystem:** Spark, Hive, Presto, DuckDB, Pandas, Arrow — universal support.

**In finance:** Parquet is the standard for market data lakes, historical tick data, and analytical datasets.

### 2.4.2 Apache Arrow

Arrow is an in-memory columnar format for efficient data exchange:

- **Zero-copy:** no serialization overhead — share memory between processes.
- **Language-agnostic:** C++, Python, Java, R — same memory format.
- **Vectorized execution:** SIMD-friendly operations.

**In finance:** Arrow enables fast data exchange between Python (pandas) and C++ (kdb+, custom engines).

### 2.4.3 ClickHouse vs. DuckDB vs. Presto

- **ClickHouse:** server-based OLAP — scales to petabytes, real-time ingestion.
- **DuckDB:** embedded OLAP — runs in-process, no server, excellent for local analytics.
- **Presto/Trino:** distributed SQL engine — federated queries across sources.

**In finance:** DuckDB for local analysis, ClickHouse for production analytics, Trino for federated queries.

## 2.5 NoSQL and document databases

### 2.5.1 MongoDB

Document database storing JSON-like documents:

- **Flexible schema:** no fixed schema — good for evolving data.
- **Horizontal scaling:** sharding across nodes.
- **Aggregation pipeline:** powerful for analytics.
- **Use cases:** logs, events, semi-structured data, prototypes.

**In finance:** MongoDB for event logs, audit trails, semi-structured reference data.

### 2.5.2 Cassandra

Wide-column store optimized for write-heavy workloads:

- **Partition key + clustering columns:** optimized for time-series queries.
- **Eventual consistency:** tunable consistency levels.
- **Linear scalability:** add nodes for more throughput.

**In finance:** Cassandra for high-throughput event stores, market data archives.

### 2.5.3 Redis

In-memory key-value store:

- **Sub-millisecond latency:** fastest database.
- **Data structures:** strings, hashes, lists, sets, sorted sets, streams.
- **Use cases:** caching, session stores, real-time features, pub/sub.

**In finance:** Redis for real-time pricing caches, session stores, feature stores (file 17).

## 2.6 Graph databases

### 2.6.1 Neo4j

Property graph database:

- **Nodes and relationships:** first-class citizens — natural for network data.
- **Cypher query language:** intuitive graph queries.
- **Use cases:** fraud detection, counterparty networks, instrument hierarchies, knowledge graphs.

**In finance:** Neo4j for counterparty exposure networks, instrument dependency graphs, fraud rings.

### 2.6.2 TigerGraph / Amazon Neptune

- **TigerGraph:** massively parallel graph processing — good for large graphs.
- **Amazon Neptune:** managed graph database — supports property graph and RDF.

## 2.7 Database selection guide

| Use case | Recommended database |
|---|---|
| Reference data, positions, trades | PostgreSQL, Oracle |
| Market data, tick data | kdb+, TimescaleDB, InfluxDB, ClickHouse |
| Historical analysis, backtests | ClickHouse, DuckDB, BigQuery, Snowflake |
| Real-time features, caching | Redis |
| Event logs, semi-structured | MongoDB, Cassandra |
| Counterparty networks | Neo4j, TigerGraph |
| Data lake analytics | DuckDB, Trino, Spark SQL |

## 2.8 References

- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
- Stonebraker, M. & Çetintemel, U. (2005). "'One size fits all': an idea whose time has come and gone." *ICDE*. — database taxonomy.
- TimescaleDB documentation: https://docs.timescale.com
- kdb+ documentation: https://code.kx.com
- ClickHouse documentation: https://clickhouse.com/docs
- InfluxDB documentation: https://docs.influxdata.com
- Apache Parquet specification: https://parquet.apache.org
- Apache Arrow documentation: https://arrow.apache.org
- MongoDB documentation: https://docs.mongodb.com
- Neo4j documentation: https://neo4j.com/docs
