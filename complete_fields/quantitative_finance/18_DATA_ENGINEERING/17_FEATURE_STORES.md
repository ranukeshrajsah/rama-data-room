---
title: "17 — Feature Stores"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/17_FEATURE_STORES.md
document_type: document
last_reviewed: 2026-11-30
---
# 17 — Feature Stores

## 17.1 What is a feature store?

A **feature store** is a centralized repository for managing ML features — computed, stored, and served features for training and inference. Feature stores solve the "training-serving skew" problem: features computed differently for training vs. inference lead to degraded model performance.

**Feature store capabilities:**
- **Feature computation:** compute features from raw data — batch and streaming.
- **Feature storage:** store features for low-latency retrieval.
- **Feature serving:** serve features to training and inference — low latency, high throughput.
- **Feature registry:** catalog features with metadata, owners, versioning.
- **Feature monitoring:** monitor feature quality, drift, and freshness.

## 17.2 Feature store architecture

```
Raw data → Feature computation → Feature store → Training/Inference
                │                    │
                │              ┌─────┴─────┐
                │              │           │
                │         Offline store  Online store
                │         (batch,       (real-time,
                │          historical)    low-latency)
                │              │           │
                │         Training       Inference
                │         pipelines      serving
```

**Key components:**
- **Offline store:** batch storage (Parquet, Delta Lake) — for training.
- **Online store:** low-latency storage (Redis, DynamoDB) — for inference.
- **Feature registry:** metadata, lineage, versioning.
- **Monitoring:** quality, drift, freshness.

## 17.3 Feature computation

### 17.3.1 Batch features

Computed offline from historical data:

- **Aggregations:** rolling means, sums, counts — 1-day, 7-day, 30-day windows.
- **Ratios:** price/volume, volatility, momentum.
- **Categorical:** sector, exchange, asset class.
- **Time-based:** day of week, month, quarter.

**Example:**
```python
# Compute 30-day rolling volatility
df["volatility_30d"] = df["returns"].rolling(30).std()

# Compute 7-day momentum
df["momentum_7d"] = df["close"] / df["close"].shift(7) - 1
```

### 17.3.2 Streaming features

Computed in real-time from streaming data:

- **Real-time aggregations:** last 5-minute volume, VWAP.
- **Event features:** time since last trade, order imbalance.
- **Stateful features:** current position, exposure.

**Example (Flink):**
```java
// Compute 5-minute rolling volume
DataStream<Trade> trades = ...;
DataStream<Feature> features = trades
    .keyBy(trade -> trade.getSymbol())
    .window(TumblingEventTimeWindows.of(Time.minutes(5)))
    .aggregate(new VolumeAggregator());
```

## 17.4 Feature serving

### 17.4.1 Offline serving

For training pipelines:

- **Batch retrieval:** query feature store for historical features.
- **Point-in-time joins:** ensure features are computed as of the correct timestamp — avoid look-ahead bias.
- **Versioning:** use specific feature versions for reproducibility.

### 17.4.2 Online serving

For real-time inference:

- **Low latency:** sub-millisecond to milliseconds — Redis, DynamoDB.
- **High throughput:** thousands to millions of requests/sec.
- **Consistency:** features must be fresh — updated in real-time.

**Example:**
```python
# Get features for inference
features = feature_store.get_online_features(
    features=["volatility_30d", "momentum_7d", "volume_5m"],
    entity_rows=[{"symbol": "AAPL"}]
)
```

## 17.5 Feature store tools

### 17.5.1 Feast

Open-source feature store:

- **Python-native:** easy integration with Python ML workflows.
- **Offline + online stores:** supports multiple backends.
- **Feature registry:** YAML-based feature definitions.
- **Point-in-time joins:** correct temporal joins for training.

### 17.5.2 Tecton

Commercial feature store:

- **Real-time features:** streaming feature computation.
- **Monitoring:** feature drift, quality, freshness.
- **Integration:** Snowflake, BigQuery, Databricks.

### 17.5.3 Hopsworks

Open-source feature store:

- **Feature monitoring:** drift detection, quality checks.
- **Integration:** Spark, Flink, Kafka.
- **UI:** feature exploration, lineage.

### 17.5.4 Databricks Feature Store

- **Unity Catalog integration:** features as Delta tables.
- **Online store:** Redis, DynamoDB.
- **MLflow integration:** experiment tracking.

## 17.6 Feature store best practices

1. **Feature reuse:** compute features once, use everywhere — avoid duplication.
2. **Point-in-time correctness:** ensure features are computed as of the correct timestamp.
3. **Versioning:** version features — track changes over time.
4. **Monitoring:** monitor feature quality, drift, freshness.
5. **Documentation:** document feature definitions, owners, usage.
6. **Governance:** control access to sensitive features.

## 17.7 References

- Feast documentation: https://docs.feast.dev
- Tecton documentation: https://docs.tecton.ai
- Hopsworks documentation: https://docs.hopsworks.ai
- Databricks Feature Store: https://docs.databricks.com/en/machine-learning/feature-store/
- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
