---
title: "06 — Data Quality and Validation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/06_DATA_QUALITY_VALIDATION.md
document_type: document
last_reviewed: 2026-11-30
---
# 06 — Data Quality and Validation

## 6.1 Data quality framework

Data quality is not a single metric but a multidimensional concept. The **data quality dimensions** relevant to finance:

- **Accuracy:** values are correct — prices match exchange records, calculations are right.
- **Completeness:** all expected data is present — no missing trades, gaps in time series.
- **Consistency:** values agree across sources — no discrepancies between vendors.
- **Timeliness:** data is fresh — prices are current, reports are on time.
- **Validity:** values conform to schemas — correct types, ranges, formats.
- **Uniqueness:** no duplicates — no double-counted trades or events.
- **Integrity:** referential constraints hold — instrument IDs exist, dates are valid.





## 6.2 Data quality tools

### 6.2.1 Great Expectations

Great Expectations (GX) is the most popular data validation framework:

- **Expectations:** declarative assertions about data — `expect_column_values_to_be_between`, `expect_column_values_to_not_be_null`.
- **Data docs:** auto-generated documentation of expectations and results.
- **Data quality scores:** percentage of expectations passing.
- **Integration:** Pandas, Spark, SQL, dbt.

**Example:**
```python
import great_expectations as gx

context = gx.get_context()
datasource = context.sources.add_pandas("market_data")
asset = datasource.add_dataframe_asset("trades")
batch_request = asset.build_batch_request(dataframe=df)

validator = context.get_validator(batch_request=batch_request)
validator.expect_column_values_to_be_between("price", min_value=0, max_value=100000)
validator.expect_column_values_to_not_be_null("symbol")
validator.expect_column_values_to_be_in_set("side", value_set=["BUY", "SELL"])
validator.save_expectation_suite(discard_failed_expectations=False)
```

### 6.2.2 dbt tests

If you use dbt for transformation, its built-in tests provide data quality:

- **Generic tests:** `unique`, `not_null`, `accepted_values`, `relationships`.
- **Singular tests:** custom SQL tests.
- **Schema tests:** defined in YAML, run as part of `dbt test`.

**Example:**
```yaml
models:
  - name: trades
    columns:
      - name: trade_id
        tests:
          - unique
          - not_null
      - name: price
        tests:
          - dbt_utils.accepted_range:
              min_value: 0
              max_value: 1000000
```

### 6.2.3 Soda

Soda provides data quality checks via YAML:

- **Checks:** schema, freshness, volume, anomaly detection.
- **SQL-based:** checks are SQL queries.
- **Integration:** Airflow, dbt, Spark.

### 6.2.4 Monte Carlo / Bigeye / Anomalo

ML-based data observability platforms:

- **Anomaly detection:** automatically detect unusual patterns.
- **Freshness monitoring:** alert on stale data.
- **Volume monitoring:** detect unexpected drops/spikes.
- **Lineage:** track data dependencies.

## 6.3 Statistical anomaly detection

For time-series data (prices, volumes), statistical methods detect anomalies:

- **Z-score:** flag values beyond $\mu \pm k\sigma$ — simple but assumes normality.
- **IQR:** flag values beyond Q1 - 1.5*IQR or Q3 + 1.5*IQR — robust to outliers.
- **Isolation Forest:** unsupervised anomaly detection — good for multivariate data.
- **Autoencoders:** neural network-based anomaly detection — learns normal patterns.
- **Seasonal decomposition:** detect anomalies in seasonal time series — STL decomposition.

**In finance:** detect bad ticks, unusual volume spikes, price jumps, data gaps.

## 6.4 Data quality in pipelines

### 6.4.1 Quality gates

Insert quality checks at pipeline boundaries:

1. **After extraction:** validate raw data — schema, basic ranges, freshness.
2. **After transformation:** validate business rules — no negative prices, no future dates, no duplicates.
3. **Before serving:** final sanity checks — row counts, aggregate values, freshness.

If a quality gate fails, the pipeline should fail — better to have no data than bad data.

### 6.4.2 Data contracts

Define data quality expectations as contracts between producers and consumers (file 14). Example:

```yaml
data_contract:
  dataset: market_data.trades
  owner: market-data-team
  schema:
    columns:
      - name: timestamp
        type: timestamp
        nullable: false
      - name: symbol
        type: string
        nullable: false
      - name: price
        type: decimal
        nullable: false
        constraints:
          min_value: 0
          max_value: 1000000
  freshness:
    max_lag_minutes: 5
  quality:
    completeness: 0.99
    uniqueness: 1.0
```

## 6.5 Data quality metrics

Track quality metrics over time:

- **Completeness:** % of expected records present.
- **Accuracy:** % of records passing validation.
- **Freshness:** time since last update.
- **Volume:** records per day/week — detect anomalies.
- **Duplicates:** % of duplicate records.
- **Null rate:** % of null values per column.

## 6.6 References

- Sculley, D. et al. (2015). "Hidden Technical Debt in Machine Learning Systems." *NeurIPS*. — data quality in ML.
- Great Expectations documentation: https://docs.greatexpectations.io
- dbt documentation: https://docs.getdbt.com
- Soda documentation: https://docs.soda.io
- Kimball, R. & Ross, M. (2013). *The Data Warehouse Toolkit*, 3rd ed.
- Wang, R. Y. & Strong, D. M. (1996). "Beyond accuracy: what data quality means to data consumers." *J. Manage. Inf. Syst.* 12(4).
