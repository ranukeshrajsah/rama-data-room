---
title: "16 — Data Contracts"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/16_DATA_CONTRACTS.md
document_type: document
last_reviewed: 2026-11-30
---
# 16 — Data Contracts

## 16.1 What are data contracts?

A **data contract** is a formal agreement between data producers and consumers that specifies: schema, data quality expectations, SLAs, ownership, and compatibility guarantees. Data contracts prevent "data downtime" — when consumers discover that producer data has changed or degraded.

**Data contract components:**
- **Schema:** column names, types, constraints.
- **Semantics:** what the data means — business definitions.
- **Quality:** completeness, accuracy, freshness expectations.
- **SLAs:** availability, latency, freshness guarantees.
- **Ownership:** who owns the data, who to contact.
- **Compatibility:** versioning, deprecation policy.

## 16.2 Data contract structure

```yaml
data_contract:
  dataset: market_data.trades
  version: "1.0"
  owner: market-data-team
  contact: market-data@example.com
  
  schema:
    type: parquet
    columns:
      - name: timestamp
        type: timestamp
        nullable: false
        description: "Trade execution timestamp (UTC)"
      - name: symbol
        type: string
        nullable: false
        description: "Instrument symbol (e.g., AAPL)"
      - name: price
        type: decimal(18,6)
        nullable: false
        description: "Trade price in USD"
        constraints:
          min_value: 0
          max_value: 1000000
      - name: quantity
        type: decimal(18,6)
        nullable: false
        description: "Trade quantity (shares)"
        constraints:
          min_value: 0
      - name: side
        type: string
        nullable: false
        constraints:
          allowed_values: ["BUY", "SELL"]
  
  quality:
    completeness: 0.999  # 99.9% of expected records present
    uniqueness: 1.0      # No duplicate trades
    freshness:
      max_lag_minutes: 5
    validation:
      - check: "price > 0"
      - check: "timestamp <= NOW()"
      - check: "symbol IN (SELECT symbol FROM instruments)"
  
  sla:
    availability: 0.999  # 99.9% uptime
    latency_p99_ms: 100  # 99th percentile latency
    freshness:
      max_delay_minutes: 5
  
  compatibility:
    versioning: semantic  # MAJOR.MINOR.PATCH
    deprecation_notice_days: 90
    breaking_changes:
      - column_removal
      - type_change
      - semantic_change
```

## 16.3 Data contract enforcement

### 16.3.1 Schema validation

- **Great Expectations:** validate data against contract expectations.
- **dbt tests:** schema tests in dbt models.
- **Pandera:** Pandas DataFrame validation.
- **JSON Schema:** validate JSON payloads.

### 16.3.2 Quality monitoring

- **Soda:** data quality checks via YAML.
- **Monte Carlo:** ML-based anomaly detection.
- **Bigeye:** data observability platform.
- **Anomalo:** automated data quality monitoring.

### 16.3.3 Contract testing

- **Producer tests:** verify producer meets contract before publishing.
- **Consumer tests:** verify consumer can read producer data.
- **Compatibility tests:** verify new versions are backward-compatible.

## 16.4 Data contract lifecycle

1. **Definition:** producer and consumer agree on contract.
2. **Implementation:** producer implements contract in pipeline.
3. **Validation:** automated tests verify contract compliance.
4. **Monitoring:** continuous monitoring of contract metrics.
5. **Evolution:** versioned changes with compatibility guarantees.
6. **Deprecation:** notify consumers before breaking changes.

## 16.5 Data contracts in finance

- **Market data:** exchanges provide data contracts — schema, quality, SLA.
- **Internal data:** trading systems provide contracts to risk, compliance, analytics.
- **Regulatory data:** regulators provide data specifications — format, quality, timing.
- **Vendor data:** data vendors provide contracts — coverage, accuracy, freshness.

## 16.6 Benefits

- **Reduced data downtime:** consumers know what to expect.
- **Faster onboarding:** new consumers understand data quickly.
- **Better collaboration:** explicit agreements between teams.
- **Improved quality:** contracts enforce quality standards.
- **Easier debugging:** when data breaks, contract tells you why.

## 16.7 References

- Dehghani, Z. (2022). *Data Mesh*. O'Reilly. — data contracts chapter.
- Great Expectations documentation: https://docs.greatexpectations.io
- dbt documentation: https://docs.getdbt.com
- Soda documentation: https://docs.soda.io
- Pandera documentation: https://pandera.readthedocs.io
