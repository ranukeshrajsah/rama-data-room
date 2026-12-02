---
title: "20.12 — Research Data Pipelines: From Raw Feeds to Analysis-Ready Datasets"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/12_data_pipelines.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.12 — Research Data Pipelines: From Raw Feeds to Analysis-Ready Datasets

## 1. The Research Data Pipeline Problem

Quant research is bottlenecked less by compute than by **data**: acquiring
clean, point-in-time, analysis-ready datasets. Raw market data arrives as
messy feeds — tick data with gaps and outliers, fundamentals with
restatements, alternative data in unstructured formats — and the pipeline
that transforms it into trustworthy research inputs determines the
validity of every downstream result. This chapter covers pipeline
architecture, point-in-time correctness, data quality engineering, and
storage/serving patterns for research data.


## 2. Point-in-Time Correctness

The cardinal sin of quant research is **look-ahead bias** — using
information that wasn't available at the decision time. It arises most
often from data, not code:

- **Restated fundamentals** — Compustat/FactSet overwrite historical
  values; a database query today returns today's (restated) numbers, not
  what was known then. Point-in-time databases (e.g., Compustat PIT,
  Sharadar SF1) preserve as-reported values.
- **Survivorship bias** — backtesting on today's constituents excludes
  delisted firms; delisted stocks underperform, inflating returns. Use
  survivorship-bias-free universes (CRSP with delisting returns, Sharadar).
- **Index membership timing** — S&P 500 additions are known in advance;
  using today's membership backtests a different strategy than was
  implementable.
- **Vendor revisions** — price adjustments, split corrections applied
  retroactively can leak future information into "historical" prices.

### 2.1 Designing for point-in-time

Every dataset should carry availability metadata:

```python
@dataclass
class PITRecord:
    value: float
    valid_from: pd.Timestamp   # when this value became known
    valid_to: pd.Timestamp     # when superseded (or NaT if current)
    source: str                # filing, vendor, ingest timestamp
```

Queries must filter `valid_from <= decision_time < valid_to`. For
fundamentals, the availability date is the filing date, not the period
end — earnings for Q4 aren't known until the 10-K is filed weeks later.

## 3. Pipeline Architecture

### 3.1 Medallion architecture

The dominant pattern for research data:

```
Raw (bronze)  →  Cleaned (silver)  →  Features (gold)
  immutable       conformed            analysis-ready
  vendor format   schema, types        point-in-time, cached
```

- **Bronze:** Land raw files/API responses verbatim; never mutate.
- **Silver:** Parse, validate, deduplicate, conform schema; quarantine
  bad records to a DLQ.
- **Gold:** Join across sources, compute features, enforce point-in-time
  semantics; this is what researchers query.

### 3.2 Batch vs streaming

- **Batch (daily/hourly):** Most quant research is batch — EOD prices,
  fundamentals, macro releases. Airflow/Prefect/Dagster orchestrate.
- **Streaming (tick):** HFT and intraday research need streaming
  ingestion (Kafka, Kinesis, Redpanda) → time-series DB (kdb+, ClickHouse,
  QuestDB) → feature store.

### 3.3 Idempotent, replayable transforms

Every pipeline stage must be re-runnable: same input → same output,
regardless of how many times it runs. Achieved via:

- **Deterministic transforms** — no wall-clock or randomness.
- **Partition overwrite semantics** — write `dt=2024-01-15/` atomically;
  reprocessing replaces, never appends.
- **Data versioning** — DVC/Delta Lake/Iceberg for silver/gold layers.

## 4. Data Quality Engineering

### 4.1 Validation layers

1. **Schema validation** — column names, types, nullability (Great
   Expectations, Pandera, dbt tests).
2. **Range/bounds checks** — prices > 0, returns within ±50%, dates
   valid.
3. **Cross-field checks** — ask > bid, high ≥ low, volume ≥ 0.
4. **Cross-source reconciliation** — vendor A vs vendor B prices agree
   within tolerance.
5. **Temporal checks** — no gaps in expected trading calendar, no
   duplicates, monotonic timestamps.

### 4.2 Anomaly detection

- **Statistical:** z-score on returns, isolation forests on feature
  vectors.
- **Rule-based:** known corporate actions (splits, dividends) must match
  price adjustments.
- **Freshness:** alert if latest data is older than expected (feed
  outage).

### 4.3 The quarantine pattern

Bad records go to a quarantine table, not silently dropped or
interpolated — researchers must know when data is missing. A price feed
with 3 missing days in 10 years is normal; silently forward-filling
creates phantom returns.

## 5. Storage and Serving

### 5.1 Storage formats

- **Parquet** — columnar, compressed, predicate pushdown; the default
  for analytical datasets.
- **Feather/Arrow IPC** — zero-copy for Python consumers.
- **HDF5/Zarr** — chunked arrays for ML tensors and large matrices.
- **Time-series DBs** — kdb+, ClickHouse, QuestDB, TimescaleDB for
  tick data with fast recent-data queries.

### 5.2 Partitioning strategy

Partition by time (and symbol) for pruning:

```
data/gold/prices/dt=2024-01-15/sym=AAPL.parquet
```

Queries touching one day scan one partition; full-history scans still
parallelize across partitions. Avoid over-partitioning (thousands of
files hurt metadata performance); typical: daily or monthly partitions,
~100MB–1GB each.

### 5.3 Caching and feature stores

- **Feature stores** (Feast, Tecton, Vertex AI Feature Store) — serve
  precomputed features with low latency and versioning.
- **In-memory caching** — Redis/Dask for hot datasets; keep working set
  in RAM for interactive research.

## 6. Worked Example: Building a PIT Fundamentals Dataset

**Problem:** Backtest an earnings-surprise strategy 2010–2023 without
look-ahead.

**Steps:**

1. Ingest quarterly fundamentals with `filing_date` and `period_end`.
2. For each record, `available_date = filing_date` (not period_end).
3. Build a PIT view: for decision date $t$, use the latest record with
   `filing_date <= t`.
4. Join with daily prices on decision date (use close of day $t-1$ for
   decisions made before open on $t$ — another classic bias).
5. Validate: check that no record's filing_date postdates the decision
   date; spot-check 20 random firms against actual filings.

**Result:** Surprise signal uses only information public at decision
time; backtest is implementable.

## 7. Anti-Patterns

1. **Using current snapshots for history** — restated fundamentals
   silently leak future information.
2. **Survivorship-biased universes** — today's index members only.
3. **Silent imputation** — filling gaps without recording that you did.
4. **Unversioned gold tables** — overwriting datasets breaks experiment
   reproducibility.
5. **No freshness monitoring** — discovering a 3-day feed outage during
   a live trading incident.

## 8. Key References

- *Advances in Financial Machine Learning* (López de Prado) — point-in-time
  data, labeling, sample weights.
- *The Financial Data Problem* — various vendor documentation (Compustat
  PIT, Sharadar, Bloomberg Enterprise Access point-in-time).
- dbt documentation (data tests); Great Expectations; Pandera.
- Delta Lake / Apache Iceberg documentation for versioned tables.
- Feast feature store documentation.
