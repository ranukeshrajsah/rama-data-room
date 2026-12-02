---
title: "20.16 Cloud Economics, Data Platforms, and ML Infrastructure for Quantitative Research"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/20_RESEARCH_INFRASTRUCTURE/16_CLOUD_ECONOMICS_DATA_PLATFORMS_ML_INFRASTRUCTURE.md
document_type: document
last_reviewed: 2026-11-30
---
# 20.16 Cloud Economics, Data Platforms, and ML Infrastructure for Quantitative Research

## 1. Introduction

This file covers the economic and architectural decisions for running quantitative research infrastructure: (i) **cloud vs. on-premise** cost analysis, (ii) **data platform** design (lakehouse, feature stores), and (iii) **ML infrastructure** for training and inference at scale. Canonical references: AWS/GCP/Azure pricing docs; Kleppmann (Designing Data-Intensive Applications); Sculley et al. (2015) *Hidden Technical Debt in ML*.

## 2. Cloud vs. On-Premise Economics

### 2.1 Cost model

For a compute workload requiring $C$ CPU-hours/month:

- **On-premise**: amortized hardware cost + power + cooling + staff + facility.
- **Cloud**: $C \times p_{\text{instance}} + egress + storage.

**Worked example 2.1.** Research cluster: 100 nodes, 64 cores each, 24/7 utilization.

- On-premise: $5k/node/year amortized + $2k power/cooling + $10k staff = $17k/node/year = $1.7M/year.
- Cloud (AWS c6i.16xlarge, 64 vCPU): $3.17/hour × 24 × 365 = $27.8k/node/year = $2.78M/year + egress.

On-premise cheaper for steady 24/7 workloads; cloud cheaper for bursty/spiky workloads.

### 2.2 Break-even analysis

Cloud wins when:

$$\text{utilization} < \frac{p_{\text{cloud}}}{p_{\text{on-prem}}} \approx 0.6$$

For 60%+ utilization, on-premise typically cheaper; below 60%, cloud wins on elasticity.

### 2.3 Hybrid architecture

- **Base load**: on-premise for steady-state compute.
- **Burst**: cloud for spikes (earnings season, backtests).
- **Data lake**: cloud object storage (S3) for data, on-premise for compute.

## 3. Data Platform Design

### 3.1 Lakehouse architecture

Modern data platform combines data lake (raw storage) + data warehouse (query optimization):

```
Raw data (parquet/JSON) → Data lake (S3/GCS)
    ↓
Curated tables (Delta Lake/Iceberg) → Data warehouse (Snowflake/BigQuery)
    ↓
Feature store → ML training → Model serving
```

### 3.2 Feature store

**Feature store** manages ML features for training and inference:

- **Offline store**: batch features for training (e.g., historical returns, volatility).
- **Online store**: real-time features for inference (e.g., current order book, sentiment).
- **Feature registry**: versioned, documented, reusable features.

Tools: Feast, Tecton, Hopsworks, Databricks Feature Store.

### 3.3 Data versioning

For reproducible research, version all data:

- **DVC (Data Version Control)**: git-like versioning for datasets.
- **Delta Lake/Iceberg**: time travel, schema evolution.
- **Snapshot isolation**: point-in-time queries for backtesting.

**Worked example 3.1.** Backtest needs data as of 2020-01-01. With Delta Lake time travel: `SELECT * FROM prices TIMESTAMP AS OF '2020-01-01'` — no need to maintain separate datasets.

## 4. ML Infrastructure

### 4.1 Training infrastructure

| Component | Options | Use case |
|---|---|---|
| Compute | GPUs (A100/H100), TPUs | Deep learning |
| Orchestration | Kubeflow, MLflow, Airflow | Experiment management |
| Hyperparameter tuning | Optuna, Ray Tune, Hyperopt | Model optimization |
| Distributed training | PyTorch DDP, Horovod, DeepSpeed | Large models |

### 4.2 Inference infrastructure

- **Batch inference**: nightly scoring, risk calculations.
- **Real-time inference**: trading signals, fraud detection.
- **Model serving**: TensorFlow Serving, TorchServe, Triton.

### 4.3 MLOps for finance

Financial ML has unique challenges:

- **Regulatory**: model risk management, explainability, audit trails.
- **Non-stationarity**: models decay, need retraining.
- **Latency**: real-time inference for trading.
- **Data quality**: missing data, corporate actions, survivorship bias.

**Worked example 4.1.** Trading signal model: daily batch inference for 10k instruments. GPU inference: 10ms/model × 10k = 100s. CPU inference: 100ms/model × 10k = 1000s. GPU saves 900s → enables faster signal generation.

## 5. Cost Optimization

### 5.1 Reserved instances vs. spot

- **Reserved**: 1–3 year commitment, 30–60% discount.
- **Spot**: interruptible, 70–90% discount, for fault-tolerant workloads.

### 5.2 Auto-scaling

- **Kubernetes HPA**: scale pods based on CPU/memory.
- **Cloud auto-scaling**: scale instances based on demand.
- **Spot instances**: for batch jobs, tolerate interruptions.

### 5.3 Data optimization

- **Columnar formats**: Parquet, ORC → 10× compression vs. CSV.
- **Partitioning**: partition by date/symbol → query only needed data.
- **Caching**: Redis/Memcached for hot data.

## 6. Canonical References

- Kleppmann, M. (2017). *Designing Data-Intensive Applications*, O'Reilly.
- Sculley, D., et al. (2015). *Hidden Technical Debt in Machine Learning Systems*, NeurIPS.
- AWS/GCP/Azure pricing documentation.
- Feast documentation; Tecton blog.
- Delta Lake/Iceberg documentation.
- Kubeflow/MLflow documentation.

## 7. Exercises

1. For a research cluster with 50 nodes at 70% utilization, compare on-premise vs. cloud cost over 3 years.
2. Design a data platform for 10 years of tick data (1TB/day): storage, compute, feature store architecture.
3. A trading model needs 10ms inference latency. Compare GPU vs. CPU vs. FPGA for inference.
4. Optimize cloud costs for a backtesting workload: 1000 simulations, 4 hours each, bursty demand. Specify instance types and scheduling.
