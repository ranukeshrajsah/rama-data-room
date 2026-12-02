---
title: "08 — Partitioning and Indexing for Time-Series Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/08_PARTITIONING_INDEXING_TIMESERIES.md
document_type: index
last_reviewed: 2024-01-16
trade_offs: "too fine → many small files (metadata overhead); too coarse → scan too much data."
---
# 08 — Partitioning and Indexing for Time-Series Data

## 8.1 The time-series access pattern

Time-series data is queried by time range: "get all trades for AAPL between 9:30 and 10:00" or "get the closing price for all symbols on 2024-01-15." The dominant access pattern is **time-range scans** — partitioning and indexing must optimize for this.

## 8.2 Partitioning strategies

### 8.2.1 Time-based partitioning

Partition by time interval — the most common for time-series:

```
market_data/
  date=2024-01-15/
    symbol=AAPL/data.parquet
    symbol=MSFT/data.parquet
  date=2024-01-16/
    ...
```

- **Daily:** good for EOD analysis, regulatory reports.
- **Hourly:** good for intraday analysis.
- **Monthly:** good for long-term historical analysis.
- **Yearly:** good for archival.

**Trade-offs:** too fine → many small files (metadata overhead); too coarse → scan too much data.

### 8.2.2 Entity-based partitioning

Partition by entity (symbol, exchange, asset class):

```
market_data/
  symbol=AAPL/
    date=2024-01-15/data.parquet
    date=2024-01-16/data.parquet
  symbol=MSFT/
    ...
```

**Advantages:** efficient for per-entity queries ("all data for AAPL"). **Disadvantages:** inefficient for cross-entity queries ("all AAPL trades at 10:00").

### 8.2.3 Multi-dimensional partitioning

Partition by multiple dimensions:

```
market_data/
  symbol=AAPL/date=2024-01-15/hour=09/data.parquet
  symbol=AAPL/date=2024-01-15/hour=10/data.parquet
  symbol=MSFT/date=2024-01-15/hour=09/data.parquet
```

**Trade-offs:** too many partitions → metadata explosion; too few → poor pruning.

### 8.2.4 Hive-style vs. hidden partitioning

- **Hive-style:** partition values in directory paths — query engines prune automatically.
- **Hidden partitioning (Iceberg):** partition values in metadata — more flexible, supports partition evolution.

## 8.3 Indexing strategies

### 8.3.1 B-tree indexes

Traditional database indexes — good for point lookups and range scans:

```sql
CREATE INDEX idx_trades_timestamp ON trades(timestamp);
CREATE INDEX idx_trades_symbol ON trades(symbol);
CREATE INDEX idx_trades_symbol_timestamp ON trades(symbol, timestamp);
```

**Composite indexes:** `(symbol, timestamp)` — efficient for "all AAPL trades in time range."

### 8.3.2 Bitmap indexes

For low-cardinality columns (symbol, exchange, side):

- **Bitmap index:** each value gets a bitmap of rows — efficient for equality and IN queries.
- **Roaring bitmaps:** compressed bitmaps — used by ClickHouse, Druid.

### 8.3.3 Min/max indexes

For sorted numeric data (timestamps, prices):

- **Min/max index:** store min/max per block — skip blocks that can't match.
- **Parquet statistics:** min/max per column chunk — predicate pushdown.

### 8.3.4 Bloom filters

For membership queries ("does this key exist?"):

- **Bloom filter:** probabilistic — false positives possible, no false negatives.
- **Use case:** skip files that definitely don't contain a key — efficient for point lookups.

### 8.3.5 Full-text indexes

For text search (news, filings, research):

- **Inverted index:** term → list of documents.
- **Use case:** search news articles, SEC filings, research reports.

## 8.4 Partitioning and indexing in practice

### 8.4.1 Parquet + Hive partitioning

```python
import pyarrow as pa
import pyarrow.parquet as pq

# Write partitioned Parquet
df = pa.Table.from_pandas(trades_df)
pq.write_to_dataset(
    df,
    root_path="s3://bucket/market_data",
    partition_cols=["symbol", "date"],
    compression="snappy"
)
```

**Query:** `SELECT * FROM trades WHERE symbol = 'AAPL' AND date = '2024-01-15'` — Spark/DuckDB prunes to only the relevant partition.

### 8.4.2 ClickHouse partitioning

```sql
CREATE TABLE trades (
    timestamp DateTime,
    symbol String,
    price Decimal(18, 6),
    quantity Decimal(18, 6)
) ENGINE = MergeTree()
PARTITION BY toYYYYMM(timestamp)
ORDER BY (symbol, timestamp);
```

- **PARTITION BY:** monthly partitions.
- **ORDER BY:** sorted by symbol, then timestamp — efficient for time-range queries per symbol.

### 8.4.3 TimescaleDB hypertables

```sql
CREATE TABLE trades (
    time TIMESTAMPTZ NOT NULL,
    symbol TEXT NOT NULL,
    price NUMERIC,
    quantity NUMERIC
);

SELECT create_hypertable('trades', 'time');

-- Automatic partitioning by time
-- Compression for older data
ALTER TABLE trades SET (
    timescaledb.compress,
    timescaledb.compress_segmentby = 'symbol'
);
```

## 8.5 Best practices

1. **Partition by time:** the dominant access pattern is time-range queries.
2. **Partition by entity:** for per-entity queries (per-symbol analysis).
3. **Avoid too many partitions:** metadata overhead — aim for < 10,000 partitions per table.
4. **Use composite indexes:** `(symbol, timestamp)` for common query patterns.
5. **Leverage column statistics:** Parquet min/max for predicate pushdown.
6. **Monitor partition sizes:** aim for ~128 MB per file — too small = overhead, too large = poor pruning.
7. **Test query patterns:** verify that partitioning/indexing actually improves your queries.

## 8.6 References

- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly. — partitioning chapters.
- Apache Parquet specification: https://parquet.apache.org
- ClickHouse documentation: https://clickhouse.com/docs
- TimescaleDB documentation: https://docs.timescale.com
- Apache Iceberg documentation: https://iceberg.apache.org
