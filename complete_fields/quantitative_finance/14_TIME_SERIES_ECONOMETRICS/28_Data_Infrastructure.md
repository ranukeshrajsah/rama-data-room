---
title: 28. Financial Time Series Databases and Data Infrastructure
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/28_Data_Infrastructure.md
document_type: document
last_reviewed: 2026-11-30
---
# 28. Financial Time Series Databases and Data Infrastructure

## 28.1 The Data Problem

Financial time series data is massive, complex, and heterogeneous:

- **Volume:** tick data for 5,000 U.S. stocks generates terabytes/day.
- **Frequency:** tick (ns), second, minute, daily, monthly, quarterly.
- **Formats:** proprietary (ITCH, OUCH), standardized (FIX, CSV), binary.
- **Quality:** missing data, anomalies, revisions (macro), corporate actions.

## 28.2 Data Sources

### 28.2.1 Academic

- **WRDS/TAQ:** U.S. equity tick data — standard for academic research.
- **CRSP:** daily stock returns, delisting returns.
- **Compustat:** fundamentals — balance sheets, income statements.
- **FRED/ALFRED:** macro time series — real-time vintages.
- **OptionMetrics:** options data.

### 28.2.2 Commercial

- **Bloomberg, Refinitiv:** real-time + historical; expensive; comprehensive.
- **Polygon.io, Databento, DxFeed:** modern APIs; pay-per-use.
- **Kibot, FirstRate:** historical tick data vendors.
- **Exchange direct:** ITCH, OUCH, Pillar for HFT.

### 28.2.3 Alternative Data

- **Satellite:** parking lot counts, crop yields.
- **Social media:** sentiment, trending topics.
- **Web scraping:** job postings, prices, reviews.
- **Credit card:** consumer spending patterns.
- **Geolocation:** foot traffic, mobility.

## 28.3 Data Infrastructure

### 28.3.1 Storage

- **Time-series databases:** InfluxDB, TimescaleDB, QuestDB — optimized for time-series.
- **Columnar formats:** Parquet, Arrow — efficient for analytics.
- **Data lakes:** S3/GCS for archival; Delta Lake for ACID.
- **Distributed:** Spark, Dask for large-scale processing.

### 28.3.2 Processing

- **ETL pipelines:** extract, transform, load — clean and standardize.
- **Stream processing:** Kafka, Flink for real-time.
- **Batch processing:** Spark, Airflow for historical.

### 28.3.3 Quality Assurance

- **Validation:** schema checks, range checks, consistency.
- **Monitoring:** data freshness, completeness, accuracy.
- **Documentation:** data dictionaries, lineage tracking.

## 28.4 Data Cleaning for Financial Time Series

Covered in Chapter 14 (microstructure) — applies equally to econometrics:

- **Timestamps:** harmonize, handle time zones, daylight saving.
- **Missing data:** identify, impute or exclude.
- **Outliers:** detect, treat (Chapter 26).
- **Corporate actions:** adjust for splits, dividends.
- **Revisions:** use real-time vintages for honest evaluation.

## 28.5 Financial Databases in Practice

### 28.5.1 Academic Research

WRDS provides TAQ, CRSP, Compustat — standard for empirical finance. Access via university subscription; cloud-based (AWS).

### 28.5.2 Quant Funds

Proprietary databases: tick data, alternative data, ML features. Infrastructure: distributed computing, low-latency storage, real-time streaming.

### 28.5.3 Central Banks

Real-time vintages (ALFRED), high-frequency data, nowcasting databases. Focus on data revisions and real-time availability.

## 28.6 Summary

Financial time series data is massive and complex — requires specialized databases (time-series, columnar), cleaning pipelines, and quality assurance. Sources range from academic (WRDS) to commercial (Bloomberg) to alternative (satellite, social media). Data infrastructure is prerequisite for all econometric analysis — garbage in, garbage out.

## References

- Hasbrouck, J. (2007). *Empirical Market Microstructure*. Oxford University Press.
- WRDS documentation; CRSP; Compustat; FRED/ALFRED.
- Taylor, J. B. (2001). *The Lost Art of Data Assimilation*. Proceedings of the National Academy of Sciences.
