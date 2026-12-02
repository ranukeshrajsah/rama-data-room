---
title: "20.04 — Data Versioning and Management: DVC, Git LFS, and Beyond"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/04_data_versioning.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.04 — Data Versioning and Management: DVC, Git LFS, and Beyond

## 1. The Data Versioning Problem in Quantitative Research

Quantitative research depends on data: market prices, fundamentals, economic
indicators, alternative data, and simulation outputs. Unlike code, data files
are large (gigabytes to terabytes), change frequently (daily market data,
quarterly earnings), and are expensive to regenerate (vendor APIs cost money,
historical data may be unavailable). When you run an experiment, you need to
know **exactly which version of the data** was used — not just the file path,
but the content at that moment.

Traditional version control (Git) is designed for text files, not large
binary data. Storing a 10 GB parquet file in Git is impractical. Data
versioning tools solve this by tracking **metadata** (checksums, sizes,
timestamps) in Git while storing the actual data in external storage
(S3, local filesystem, HDFS).

This chapter covers the dominant data versioning tools (DVC, Git LFS, lakeFS,
Delta Lake, Apache Iceberg) and best practices for managing research data.

## 2. Why Data Versioning Matters

### 2.1 Reproducibility

Without data versioning, you can't reproduce an experiment:

- "I ran this backtest last month and got a Sharpe of 1.5, but now I get 1.3"
  — was the data updated? Was there a bug fix? You can't tell.
- "The model was trained on data through December 2023" — but which exact
  snapshot? Daily data has intraday timestamps; the exact cutoff matters.

### 2.2 Collaboration

Multiple researchers working on the same dataset need to:

- Share data without copying files manually.
- Track who changed what and when.
- Merge data updates without conflicts.
- Branch data for experiments (e.g., "what if we exclude meme stocks?").

### 2.3 Auditability

For regulatory compliance and research integrity:

- Prove which data was used for a published result.
- Track data lineage (where did this number come from?).
- Detect data corruption or tampering.

### 2.4 Experiment tracking

Link experiments to specific data versions:

- "Experiment 123 used data version abc123"
- "If I change the data, I can rerun all dependent experiments."

## 3. DVC (Data Version Control)

### 3.1 Overview

DVC is a command-line tool that brings Git-like version control to data.
It tracks data files with `.dvc` files (small text files containing
metadata) while storing actual data in a remote storage (S3, GCS, local).

### 3.2 Basic workflow

```bash
# Initialize DVC in a Git repo
git init
dvc init

# Add data to DVC
dvc add data/market_prices.parquet
# Creates: data/market_prices.parquet.dvc (metadata file)

# Commit the .dvc file to Git
git add data/market_prices.parquet.dvc
git commit -m "Add market prices data"

# Push data to remote storage
dvc push
```

### 3.3 DVC file format

`.dvc` files contain:

```yaml
outs:
- md5: a3f2b1c4d5e6f7a8b9c0d1e2f3a4b5c6
  size: 1073741824  # 1 GB
  hash: md5
  path: market_prices.parquet
```

This file is committed to Git; the actual data is stored remotely.

### 3.4 DVC remote storage

Configure remote storage:

```bash
# S3
dvc remote add -d myremote s3://my-bucket/dvc-cache

# GCS
dvc remote add -d myremote gs://my-bucket/dvc-cache

# Local
dvc remote add -d myremote /path/to/storage
```

### 3.5 DVC pipelines

DVC extends to pipeline management:

```bash
# Create a pipeline stage
dvc run -n preprocess \
    -d data/raw.parquet \
    -o data/processed.parquet \
    python preprocess.py

# Run pipeline
dvc repro

# Visualize pipeline
dvc dag
```

### 3.6 DVC for quant research

```bash
# Version daily market data
dvc add data/daily_prices_2024.parquet

# Version model predictions
dvc add results/predictions_run123.parquet

# Version trained models
dvc add models/lstm_model_v2.pkl

# Link experiments to data versions
# In your experiment tracking system, log:
#   data_version: $(dvc get-url data/daily_prices_2024.parquet)
```

## 4. Git LFS (Large File Storage)

### 4.1 Overview

Git LFS extends Git to handle large files by storing pointers in Git and
actual files in a separate LFS server. Unlike DVC, Git LFS stores files
in a centralized server, not distributed storage.

### 4.2 Basic usage

```bash
# Install Git LFS
git lfs install

# Track large file types
git lfs track "*.parquet"
git lfs track "*.h5"
git lfs track "*.pt"
git lfs track "*.pkl"

# Add and commit
git add .gitattributes
git add data/large_file.parquet
git commit -m "Add large data file"
git push
```

### 4.3 Git LFS vs DVC

| Feature | Git LFS | DVC |
|---|---|---|
| Storage | Centralized LFS server | Distributed (S3, local) |
| File size limit | 2 GB per file (GitHub) | Unlimited |
| Collaboration | Good | Better (Git-like branching) |
| Pipeline support | No | Yes (DVC pipelines) |
| Learning curve | Low | Medium |
| Cost | GitHub LFS bandwidth/storage fees | Storage costs only |

**When to use Git LFS:** Simple workflows, small teams, GitHub-centric.
**When to use DVC:** Complex pipelines, large datasets, distributed teams,
need for data versioning + pipeline management.

## 5. Data Lakes and Lakehouse Architectures

### 5.1 Data lakes

A data lake is a storage repository that holds raw data in native format
until needed. For quant research:

- **Raw data** — tick data, order book snapshots, news feeds.
- **Processed data** — cleaned, normalized, feature-engineered.
- **Derived data** — backtest results, model predictions.

Data lakes use object storage (S3, GCS, Azure Blob) for scalability and
cost-effectiveness.

### 5.2 Delta Lake

Delta Lake is an open-source storage layer that brings ACID transactions
to data lakes. Built on Parquet, it adds:

- **ACID transactions** — atomic writes, consistent reads.
- **Time travel** — query historical versions of data.
- **Schema enforcement** — prevent schema drift.
- **Z-ordering** — optimize query performance.

```python
from delta.tables import DeltaTable

# Write data
df.write.format("delta").mode("overwrite").save("s3://lake/market_data")

# Time travel: read historical version
df_v1 = spark.read.format("delta").option("versionAsOf", 1).load("s3://lake/market_data")

# Update data
DeltaTable.forPath(spark, "s3://lake/market_data").update(
    condition="symbol = 'AAPL'",
    set={"price": "price * 1.01"}
)
```

### 5.3 Apache Iceberg

Iceberg is another table format for data lakes, designed for large-scale
analytics:

- **Partition evolution** — change partitioning without rewriting data.
- **Hidden partitioning** — queries don't need to know partition scheme.
- **Snapshot isolation** — consistent reads across concurrent writes.
- **Catalog integration** — works with Hive, Nessie, AWS Glue.

### 5.4 Lakehouse architecture

Combines data lake storage with data warehouse features:

- **Storage** — object storage (S3) for cost and scalability.
- **Table format** — Delta Lake or Iceberg for ACID transactions.
- **Query engine** — Spark, Trino, Presto for SQL analytics.
- **Catalog** — Hive Metastore, AWS Glue, Nessie for metadata.

For quant research, a lakehouse provides:
- Versioned data with time travel.
- ACID transactions for concurrent access.
- SQL query interface for ad-hoc analysis.
- Integration with experiment tracking tools.

## 6. Data Quality and Validation

### 6.1 Data validation

Before using data in research, validate:

```python
def validate_market_data(df):
    """Validate market data quality."""
    errors = []
    
    # Check for missing values
    if df.isnull().any().any():
        errors.append(f"Missing values: {df.isnull().sum().sum()} cells")
    
    # Check for negative prices
    if (df['price'] < 0).any():
        errors.append("Negative prices found")
    
    # Check for duplicate timestamps
    if df.duplicated(subset=['timestamp']).any():
        errors.append("Duplicate timestamps found")
    
    # Check for unrealistic returns
    returns = df['price'].pct_change()
    if (returns.abs() > 0.5).any():  # >50% daily move
        errors.append("Unrealistic returns (>50%) found")
    
    # Check timestamp coverage
    expected_freq = '1D'
    if not df['timestamp'].diff().dt.days.eq(1).all():
        errors.append("Missing trading days")
    
    return errors
```

### 6.2 Data lineage

Track where data comes from and how it's transformed:

```python
# Using OpenLineage or similar
from openlineage.client import OpenLineageClient

client = OpenLineageClient()
client.emit(
    event_type="COMPLETE",
    inputs=[Dataset(namespace="s3://raw", name="market_data.parquet")],
    outputs=[Dataset(namespace="s3://processed", name="features.parquet")],
    job=Job(namespace="quant", name="feature_engineering"),
    run=Run(runId=str(uuid.uuid4())),
)
```

### 6.3 Data catalogs

Catalogs provide metadata management:

- **AWS Glue Data Catalog** — managed catalog for AWS.
- **Apache Hive Metastore** — open-source catalog.
- **DataHub** — open-source metadata platform.
- **Amundsen** — data discovery and metadata.

## 7. Best Practices for Quant Data Management

### 7.1 Directory structure

```
data/
├── raw/              # Original data from vendors (immutable)
│   ├── bloomberg/
│   ├── reuters/
│   └── internal/
├── processed/        # Cleaned, normalized data
│   ├── daily_prices/
│   ├── fundamentals/
│   └── alternative/
├── features/         # Engineered features for ML
│   ├── technical/
│   ├── fundamental/
│   └── alternative/
└── results/          # Backtest results, predictions
    ├── backtests/
    ├── predictions/
    └── reports/
```

### 7.2 Naming conventions

- **Dates:** ISO 8601 format (`2024-01-15`).
- **Versions:** semantic versioning (`v1.0.0`) or date-based (`2024-01-15`).
- **Checkpoints:** include run ID or git commit hash.

### 7.3 Retention policies

- **Raw data:** keep indefinitely (or as long as vendor license allows).
- **Processed data:** keep 3–5 years.
- **Results:** keep 1–2 years or as required by compliance.
- **Logs:** keep 30–90 days.

### 7.4 Backup and disaster recovery

- **3-2-1 rule:** 3 copies, 2 different media, 1 offsite.
- **Automated backups:** daily/weekly incremental, monthly full.
- **Test restores:** verify backups work.

## 8. Integration with Experiment Tracking

Link data versions to experiments:

```python
import mlflow
import dvc

# Get current data version
data_version = dvc.api.get_url("data/daily_prices.parquet")

with mlflow.start_run():
    # Log data version
    mlflow.log_param("data_version", data_version)
    mlflow.log_param("data_checksum", "a3f2b1c4d5e6f7a8")
    
    # Run experiment
    results = backtest(data_version)
    
    # Log results
    mlflow.log_metric("sharpe", results.sharpe)
```

## 9. Anti-Patterns in Data Versioning

1. **No versioning** — "final_data_v3_REALLY_final.parquet" in a shared
   drive.
2. **Versioning code but not data** — can't reproduce experiments.
3. **Manual data management** — copying files, no tracking of changes.
4. **No data validation** — using corrupted or incomplete data.
5. **Over-versioning** — creating a new version for every small change;
   batch changes into meaningful versions.
6. **Ignoring storage costs** — keeping all versions forever without
   cleanup.

## 10. Key References

- DVC documentation (`dvc.org/doc`).
- Git LFS documentation (`git-lfs.github.com`).
- Delta Lake documentation (`delta.io`).
- Apache Iceberg documentation (`iceberg.apache.org`).
- *Designing Data-Intensive Applications* (Kleppmann) — data systems.
- OpenLineage specification.
- DataHub documentation (`datahubproject.io`).
