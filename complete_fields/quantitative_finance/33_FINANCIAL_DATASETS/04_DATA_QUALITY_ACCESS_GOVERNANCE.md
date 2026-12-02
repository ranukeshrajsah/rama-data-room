---
title: "Financial Datasets — Data Quality, Access, and Governance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/04_DATA_QUALITY_ACCESS_GOVERNANCE.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Data quality issues, point-in-time methodology, access methods, licensing, and governance for quantitative finance datasets."
---
# Financial Datasets — Data Quality, Access, and Governance

**Status:** Deep
**Scope:** Data quality issues, point-in-time methodology, access methods, licensing, and governance for quantitative finance datasets.

---

## 1. Data Quality Framework

### 1.1 Completeness

- **Missing data:** Gaps in time series, missing fields, delisted securities.
- **Causes:** Trading halts, data vendor errors, corporate actions, survivorship bias.
- **Detection:** Check for NaN, gaps, outliers; cross-reference with multiple sources.
- **Correction:** Interpolation (careful), backfill from alternative sources, flag for manual review.

### 1.2 Accuracy

- **Price errors:** Bad ticks, decimal errors, split adjustments.
- **Corporate actions:** Incorrect split/dividend adjustments.
- **Timestamp errors:** Time zone issues, daylight saving, exchange timestamps.
- **Detection:** Cross-check with exchange data; verify corporate actions; check timestamp alignment.
- **Correction:** Use exchange-verified data; apply corrections; maintain audit trail.

### 1.3 Timeliness

- **Latency:** Real-time vs. delayed vs. end-of-day.
- **Revisions:** Macro data revised; historical data changes.
- **Corporate actions:** Announced vs. effective dates.
- **Best practice:** Use point-in-time data; track revisions; maintain vintage history.

### 1.4 Consistency

- **Cross-source:** Same security priced differently across vendors.
- **Cross-time:** Methodology changes; index rebalancing; data vendor updates.
- **Detection:** Cross-check with multiple sources; compare overlapping periods.
- **Resolution:** Choose authoritative source; document adjustments; maintain version control.

### 1.5 Validity

- **Outliers:** Bad ticks, flash crashes, data errors.
- **Corporate actions:** Verify split/dividend factors.
- **Detection:** Statistical outlier detection; manual review of extreme values.
- **Correction:** Flag and exclude; use robust estimators; document exclusions.

---


## 2. Point-in-Time (PIT) Methodology

### 2.1 Why PIT Matters

- **Look-ahead bias:** Using data not available at decision time overstates backtest performance.
- **Restatements:** Companies restate financials; historical data changes.
- **Earnings announcements:** Reported after period end; not available during period.
- **Index changes:** Constituent changes announced in advance; effective later.

### 2.2 PIT Data Sources

- **Compustat PIT:** Point-in-time fundamentals (as originally reported).
- **Bloomberg PIT:** Point-in-time data for equities, fixed income.
- **Refinitiv PIT:** Point-in-time data.
- **CRSP:** Includes delisting returns; point-in-time prices.
- **ALFRED (St. Louis Fed):** Real-time macro vintages.

### 2.3 PIT Implementation

- **Snapshot approach:** Store data as-of each date; query historical state.
- **Vintage approach:** Track all revisions; use vintage at time $t$.
- **Announcement dates:** Use announcement date, not period end, for earnings.
- **Index membership:** Use historical constituents, not current.

### 2.4 Common PIT Errors

- **Using restated earnings:** Overstates earnings growth.
- **Using current index membership:** Survivorship bias.
- **Using period-end data:** Look-ahead bias for earnings.
- **Ignoring announcement lags:** Using data before it's public.

---

## 3. Survivorship Bias

### 3.1 Definition

Backtesting only on currently-listed securities overstates returns because delisted companies (which often underperform) are excluded.

### 3.2 Magnitude

- **US equities:** ~0.5–1% per year overstatement for equal-weighted portfolios.
- **Small caps:** Larger bias due to higher delisting rates.
- **International:** Varies by market; emerging markets higher bias.

### 3.3 Solutions

- **CRSP:** Includes delisting returns; comprehensive US coverage.
- **Compustat:** Includes delisted companies (with PIT).
- **Commercial vendors:** Bloomberg, Refinitiv include delistings.
- **Index data:** Use historical index constituents, not current.

### 3.4 Implementation

- **Include delistings:** Add delisting returns to final period.
- **Use delisting codes:** CRSP provides codes for delisting reason.
- **Handle missing data:** Delisted companies may have missing final prices.

---

## 4. Access Methods

### 4.1 Direct Exchange Feeds

- **Latency:** Microseconds to milliseconds.
- **Cost:** High (hardware, co-location, data fees).
- **Coverage:** Exchange-specific.
- **Best for:** HFT, market making, latency-sensitive strategies.

### 4.2 Commercial Data Vendors

- **Bloomberg B-PIPE:** Real-time, global.
- **Refinitiv Eikon:** Real-time, global.
- **ICE Data:** Fixed income, commodities.
- **CME DataMine:** Futures, options.
- **Cost:** $$–$$$$ depending on coverage and latency.
- **Best for:** Institutional trading, research, risk management.

### 4.3 Academic Databases

- **WRDS:** CRSP, Compustat, TAQ, OptionMetrics.
- **Cost:** Free for academics; subscription for others.
- **Best for:** Academic research, factor models, empirical asset pricing.

### 4.4 Free/Public Data

- **FRED, BIS, IMF, World Bank:** Macro data.
- **SEC EDGAR:** US filings.
- **Yahoo Finance, Stooq:** Equities, FX (unofficial).
- **Kaggle:** Mixed datasets.
- **Crypto APIs:** Binance, Coinbase, CoinGecko.
- **Cost:** Free.
- **Best for:** Education, backtesting, proof-of-concept.

### 4.5 Cloud Data Platforms

- **AWS Data Exchange:** Third-party datasets.
- **GCP BigQuery:** Public datasets + custom.
- **Azure Data Marketplace:** Third-party datasets.
- **Snowflake Data Marketplace:** Shared datasets.
- **Cost:** Usage-based.
- **Best for:** Scalable analytics, collaboration.

---

## 5. Licensing and Compliance

### 5.1 Vendor Licensing

- **Redistribution:** Most vendors prohibit redistribution.
- **Usage limits:** Number of users, queries, internal vs. external use.
- **Derivatives:** Creating derived datasets may require license.
- **Audit rights:** Vendors may audit usage; maintain records.
- **Termination:** Data must be deleted or returned on termination.

### 5.2 Regulatory Compliance

#### MiFID II (EU)

- **Transaction reporting:** All trades must be reported to regulators.
- **Record keeping:** 5-year retention of communications and transactions.
- **Best execution:** Must demonstrate best execution to clients.
- **Research unbundling:** Research payments must be separate from execution.

#### MAR (EU)

- **Market abuse:** Prohibition on insider trading, market manipulation.
- **Ad hoc disclosures:** Material information must be disclosed immediately.
- **Short selling:** Reporting requirements for net short positions.

#### Dodd-Frank (US)

- **Swap reporting:** All swaps must be reported to swap data repositories.
- **Clearing:** Standardized swaps must be cleared.
- **Volcker Rule:** Banks cannot engage in proprietary trading.
- **Stress testing:** Annual stress tests for large banks.

#### GDPR (EU)

- **Personal data:** Protection of EU residents' data.
- **Consent:** Explicit consent for data processing.
- **Right to erasure:** Individuals can request data deletion.
- **Data localization:** Some data must stay in EU.

#### CCPA (California)

- **Consumer privacy:** Right to know, delete, opt-out of sale.
- **Business obligations:** Disclose data collection, provide opt-out.

### 5.3 Data Security

- **Encryption:** AES-256 at rest, TLS 1.3 in transit.
- **Access control:** Role-based access, MFA, least privilege.
- **Audit trails:** Log all access, modifications, deletions.
- **Incident response:** Breach notification (72 hours GDPR), forensics.
- **Backup:** Regular backups, disaster recovery plan.

### 5.4 Intellectual Property

- **Copyright:** Market data may be copyrighted.
- **Database rights:** EU has sui generis database rights.
- **Patents:** Some data methodologies may be patented.
- **Trade secrets:** Proprietary data may be trade secret.

---

## 6. Data Governance Framework

### 6.1 Data Ownership

- **Business owner:** Defines requirements, approves access.
- **Data steward:** Manages data quality, lineage, metadata.
- **Data custodian:** Maintains infrastructure, backups.
- **Data consumer:** Uses data for analysis, reporting.

### 6.2 Data Lineage

- **Source:** Where data originates.
- **Transformations:** How data is processed, cleaned, aggregated.
- **Destinations:** Where data is stored, consumed.
- **Tools:** Apache Atlas, Collibra, Alation, DataHub.

### 6.3 Data Quality Monitoring

- **Automated checks:** Completeness, accuracy, consistency, timeliness.
- **Dashboards:** Data quality metrics, alerts.
- **SLAs:** Data freshness, availability, accuracy targets.
- **Remediation:** Process for fixing data issues.

### 6.4 Data Catalog

- **Metadata:** Description, owner, classification, lineage.
- **Search:** Find datasets by name, tag, domain.
- **Access control:** Who can see, use, modify data.
- **Tools:** DataHub, Amundsen, Alation, Collibra.

### 6.5 Data Retention

- **Regulatory:** MiFID II 5 years, MAR 5 years, GDPR varies.
- **Business:** Varies by use case; cost vs. value.
- **Archival:** Cold storage for historical data; compression.
- **Deletion:** Secure deletion when retention expires.

---

## 7. Best Practices

### 7.1 Data Acquisition

- **Multiple sources:** Cross-check with 2+ sources.
- **Point-in-time:** Use PIT data for backtesting.
- **Documentation:** Record source, date, methodology.
- **Validation:** Automated + manual checks.

### 7.2 Data Storage

- **Version control:** Track changes, maintain history.
- **Backup:** Regular backups, offsite storage.
- **Encryption:** Encrypt sensitive data.
- **Access control:** Restrict access to need-to-know.

### 7.3 Data Usage

- **Audit trail:** Log all data access, transformations.
- **Reproducibility:** Document all data processing steps.
- **Quality checks:** Validate outputs before use.
- **Feedback:** Report data issues to vendors/stewards.

### 7.4 Data Sharing

- **Internal:** Governed by data catalog, access controls.
- **External:** Licensed vendors, public data, partnerships.
- **Compliance:** Check licensing, regulatory requirements.
- **Security:** Encrypt, authenticate, authorize.

---

## 8. Common Pitfalls

### 8.1 Data Snooping

- **Problem:** Testing many hypotheses on same data; false discoveries.
- **Solution:** Out-of-sample testing, multiple testing correction, pre-registration.

### 8.2 Overfitting

- **Problem:** Model fits noise in training data.
- **Solution:** Regularization, cross-validation, parsimony.

### 8.3 Data Mining

- **Problem:** Searching for patterns without theoretical basis.
- **Solution:** Hypothesis-driven research, economic rationale, out-of-sample validation.

### 8.4 Vendor Lock-in

- **Problem:** Proprietary formats, high switching costs.
- **Solution:** Standard formats (Parquet, CSV), open-source tools, multi-vendor strategy.

### 8.5 Data Breaches

- **Problem:** Unauthorized access, data theft.
- **Solution:** Encryption, access controls, monitoring, incident response.

---

## 9. Implementation Notes

- **Python:** `pandas` for data manipulation; `pyarrow` for Parquet; `duckdb` for analytics; `great_expectations` for validation.
- **Storage:** S3/GCS for raw data; Parquet for processed; DuckDB/ClickHouse for analytics.
- **Validation:** Great Expectations, dbt tests, custom checks.
- **Governance:** DataHub/Amundsen for catalog; Apache Atlas for lineage; Collibra for stewardship.
