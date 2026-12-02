---
title: "04 — File Formats for Financial Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/04_FILE_FORMATS.md
document_type: document
last_reviewed: 2024-01-16
use_cases: "data exchange, streaming ingestion, small datasets, human inspection."
---
# 04 — File Formats for Financial Data

## 4.1 Why file formats matter

Financial data volumes are enormous: a single exchange can generate terabytes of tick data per day. The choice of file format affects storage cost, query performance, compression ratio, and ecosystem compatibility. The wrong format can make analytics 10-100x slower.

## 4.2 Columnar vs. row formats

### 4.2.1 Row-oriented formats

Row formats store all fields of a record together — optimal for writing and reading complete records:

- **CSV:** universal but uncompressed, slow to parse, no schema.
- **JSON:** flexible, human-readable, verbose, slow to parse.
- **Avro:** binary, schema-based, good for serialization.
- **ORC:** columnar with row-group indexes — hybrid.
- **HDF5:** hierarchical, chunked, compression — good for scientific data.

**Use cases:** data exchange, streaming ingestion, small datasets, human inspection.

### 4.2.2 Columnar formats

Column formats store data by column — optimal for analytical queries that access few columns:

- **Parquet:** the dominant columnar format — compression, predicate pushdown, ecosystem support.
- **ORC:** similar to Parquet, used by Hive.
- **Arrow IPC:** in-memory columnar — zero-copy exchange.

**Use cases:** data lakes, analytics, ML training, historical storage.

## 4.3 Parquet in detail

### 4.3.1 Structure

Parquet files are organized hierarchically:

```
File
├── Row Group 1
│   ├── Column Chunk 1 (all values for column 1 in row group)
│   ├── Column Chunk 2 (all values for column 2 in row group)
│   └── ...
├── Row Group 2
│   └── ...
└── Footer (metadata: schema, statistics, offsets)
```

- **Row groups:** ~128 MB each — the unit of parallelism.
- **Column chunks:** stored together — efficient column scans.
- **Pages:** within column chunks — encoding + compression units.
- **Footer:** schema, row counts, min/max statistics per column chunk — enables predicate pushdown.

### 4.3.2 Encoding and compression

- **Dictionary encoding:** for low-cardinality columns (symbols, exchanges) — store unique values once, reference by index.
- **Run-length encoding (RLE):** for repetitive data (timestamps, flags).
- **Delta encoding:** for sorted numeric data (timestamps, prices) — store differences.
- **Bit-packing:** for small integer ranges.
- **Compression:** Snappy (fast), Gzip (high ratio), Zstd (balanced), LZ4 (fastest).

### 4.3.3 Predicate pushdown

Parquet stores min/max statistics for each column chunk in the footer. Query engines (Spark, DuckDB, Trino) read the footer first, skip row groups that can't match the filter — dramatically reduces I/O for selective queries.

**Example:** `SELECT * FROM trades WHERE symbol = 'AAPL' AND date = '2024-01-15'` — the engine reads only row groups where `symbol` min/max includes 'AAPL' and `date` includes '2024-01-15'.

### 4.3.4 Partitioning

Partition data by common query dimensions:

```
market_data/
  symbol=AAPL/
    date=2024-01-15/
      data.parquet
    date=2024-01-16/
      data.parquet
  symbol=MSFT/
    ...
```

**Hive-style partitioning** creates directories per partition — query engines prune partitions automatically. **Z-ordering** (Delta Lake) or **clustering** (Iceberg) provides multi-dimensional sorting within files.

## 4.4 Avro

Apache Avro is a row-based binary format with embedded schema:

- **Schema evolution:** schema is stored with data — readers can handle schema changes.
- **Compact:** binary encoding, ~30% smaller than JSON.
- **Fast:** no parsing overhead — direct deserialization.
- **Use cases:** Kafka message serialization, data lake ingestion, Hadoop ecosystems.

## 4.5 ORC

Optimized Row Columnar — Hive's columnar format:

- **Columnar storage:** similar to Parquet.
- **Predicate pushdown:** min/max, bloom filters.
- **ACID support:** transactional tables in Hive.
- **Compression:** Zlib, Snappy, LZO.

**Parquet vs. ORC:** Parquet has broader ecosystem support; ORC is optimized for Hive. For new projects, prefer Parquet.

## 4.6 HDF5

Hierarchical Data Format — designed for scientific data:

- **Hierarchical structure:** groups and datasets — like a filesystem.
- **Chunked storage:** efficient partial I/O — read subsets without loading entire file.
- **Compression:** per-dataset compression.
- **Self-describing:** metadata embedded in file.
- **Parallel I/O:** MPI-IO support for distributed access.

**Use cases:** numerical arrays, scientific simulations, large multidimensional arrays, model checkpoints.

## 4.7 Zarr

Chunked, compressed N-dimensional arrays for cloud storage:

- **Chunked:** divide arrays into chunks — parallel I/O, partial reads.
- **Cloud-native:** designed for object storage (S3, GCS).
- **Compression:** per-chunk compression.
- **Parallel:** concurrent chunk reads/writes.
- **Use cases:** large numerical arrays, ML datasets, climate data, medical imaging.

**In finance:** Zarr for large market data arrays, feature matrices, model checkpoints.

## 4.8 NetCDF

Network Common Data Form — self-describing format for multidimensional data:

- **Dimensions, variables, attributes:** metadata-rich.
- **Chunked storage:** efficient partial I/O.
- **Compression:** per-variable compression.
- **Use cases:** climate data, oceanography, atmospheric science, geospatial data.

**In finance:** NetCDF for time-series panels, economic data, spatial-temporal data.

## 4.9 Format selection guide

| Use case | Recommended format |
|---|---|
| Data lake analytics | Parquet |
| Streaming ingestion | Avro, JSON, Protobuf |
| Hive/Spark | Parquet or ORC |
| Scientific arrays | HDF5, Zarr, NetCDF |
| ML training data | Parquet, Arrow, TFRecord |
| Configuration/metadata | JSON, YAML, TOML |
| Interchange | Arrow IPC, Parquet |

## 4.10 References

- Apache Parquet specification: https://parquet.apache.org
- Apache Avro specification: https://avro.apache.org
- Apache ORC specification: https://orc.apache.org
- HDF5 documentation: https://www.hdfgroup.org
- Zarr documentation: https://zarr.readthedocs.io
- NetCDF documentation: https://www.unidata.ucar.edu/software/netcdf
- Apache Arrow documentation: https://arrow.apache.org
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
