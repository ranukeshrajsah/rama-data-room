---
title: Data Construction Methodology
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/11_DATA_CONSTRUCTION_METHODOLOGY.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Methods for constructing research-grade datasets: survivorship-bias-free index construction, point-in-time database building, delisting handling, corporate-action adjustment, and data licensing/legal considerations."
---
# Data Construction Methodology

**Status:** Deep (first pass)
**Scope:** Methods for constructing research-grade datasets: survivorship-bias-free index construction, point-in-time database building, delisting handling, corporate-action adjustment, and data licensing/legal considerations.

The quality of any quantitative research program is bounded by its data. This file covers the methodological core: how to build datasets that don't silently bias results, how to handle the messy reality of corporate actions and survivorship, and the legal framework governing data use.

---

## 1. Survivorship Bias

### 1.1 The Problem

Survivorship bias arises when the dataset only includes entities that survived to the end of the sample period. In equity research, a dataset of "all stocks listed on NYSE in 1990" that only includes stocks still listed in 2020 misses every delisted firm — bankruptcies, acquisitions, going-private transactions. The missing firms tend to have poor returns, so the biased sample overstates average returns.

**Magnitude**: Shumway (1997) estimated that ignoring delisting bias inflates US equity returns by ~0.3–0.5% per year and materially affects size/value factor estimates. For small-cap and microcap strategies, the bias can be several percent annually.

### 1.2 Sources of Survivorship Bias

| Source | Example | Fix |
|--------|---------|-----|
| Delistings | Bankrupt firms vanish from CRSP `dsf` unless `dlret` used | Include delisting returns |
| Mergers/acquisitions | Target firms disappear | Include delisting proceeds |
| Index reconstitution | S&P 500 adds/drops | Use point-in-time index membership |
| Fund liquidations | Dead hedge funds absent from databases | Use survivorship-free fund databases (e.g., HFR with dead funds) |
| Private company failures | VC databases miss failed startups | Acknowledge limitation; use deal-level data |

### 1.3 CRSP Delisting Handling — Technical Detail

CRSP's `dsf` file handles delistings via distribution codes:

- `dlret`/`dlprc`: delisting return and delisting price — the terminal value for stocks that delist.
- `dshrdel`: delisting shares — shares outstanding at delisting.
- `delistingtype`: reason (merger, bankruptcy, exchange transfer, etc.).

The correct return computation for a stock delisting at date $t$:
$$R_t^{total} = \frac{P_t^{delist} + D_t}{P_{t-1}} - 1$$
where $P_t^{delist}$ is the delisting price (or zero for bankruptcy with no recovery). CRSP's `ret` field already incorporates `dlret` for delisting dates — but only if you don't filter out delisted observations.

**Common mistake**: merging CRSP with Compustat on `gvkey`/`permno` after restricting to firms with current fundamentals — this drops all delisted firms because Compustat also has survivorship issues for dead firms (though Compustat does retain delisted firms' historical data if you use `linktype` correctly).

---

## 2. Point-in-Time (PIT) Database Construction

### 2.1 The Look-Ahead Problem

Backtests fail when they use information that wasn't available at the time of the decision. Sources of look-ahead:

1. **Revised macro data**: final GDP/CPI values used for historical dates (fix: ALFRED vintages).
2. **Restated financials**: Compustat values reflect restatements; original filings differ (fix: use `datadate` + lag, or Compustat's "as-reported" vs. "as-restated" distinction — mostly unavailable).
3. **Index membership**: using current S&P 500 constituents for historical backtests (fix: point-in-time membership from index providers or CRSP index files).
4. **Analyst estimates**: IBES consensus reflects information available at publication, but the "current" snapshot includes later revisions.
5. **Corporate actions**: stock splits announced before ex-date; using post-split prices for pre-announcement dates.

### 2.2 PIT Construction Principles

1. **Timestamp everything**: every data point needs a `known_at` timestamp (when the market could have known it), separate from `event_date` (when the underlying event occurred).
2. **As-of joins**: when merging datasets, join on `known_at <= decision_date`, never on `event_date`.
3. **Vintage preservation**: keep every version of revised data with its release timestamp.
4. **Publication lags**: apply conservative lags where exact timestamps are unavailable (e.g., fundamentals available ~60 days after quarter-end).
5. **Audit trail**: log every transformation so a skeptical reviewer can verify no look-ahead exists.

### 2.3 Example: PIT Fundamentals Merge

```text
Compustat fundq (datadate = fiscal quarter end)
  + assumed publication lag = 45 days
  + merge with CRSP returns on (permno, calendar quarter)
  → returns for quarter Q use fundamentals from quarter Q-1
```

This is the standard Fama–French approach: June portfolios formed with prior fiscal-year data.

---

## 3. Index Construction Without Survivorship Bias

### 3.1 The Challenge

Standard indices (S&P 500, Russell 1000) are reconstituted periodically. A backtest using "current" index membership misses firms that were in the index historically but have since been removed — typically poor performers.

### 3.2 Solutions

| Method | Source | Cost |
|--------|--------|------|
| CRSP index files | `crsp.dsp500list`/`dji500list`/`sp500list` | Academic (WRDS) |
| Compustat index membership | `comp.idx`/`idx_link` tables | Academic |
| S&P DJI constituent history | Vendor purchase | $$$ |
| Russell reconstitution data | FTSE Russell | $$ |
| Reconstruct from CRSP | Market-cap rank + eligibility rules | Free (WRDS) |

### 3.3 Reconstructing Index Membership

For US equities, a reasonable approximation:

1. Universe: NYSE/Amex/Nasdaq common stocks (`shrcd` 10–12).
2. Eligibility: positive market cap, price > $1, sufficient trading history.
3. Rank by market cap; select top N (500 for S&P 500 approximation).
4. Reconstitute annually (or semi-annually for Russell).

This won't exactly match S&P's committee decisions but eliminates survivorship bias. Academic papers increasingly use this "reconstructed" approach for factor research.

### 3.4 Total-Return vs. Price-Return Indices

- **Price-return**: capital appreciation only — understates total return by dividend yield (~2% for US equities).
- **Total-return**: includes dividends reinvested — the correct measure for investor returns.
- CRSP `ret` is total return; use it for all performance analysis.

---

## 4. Corporate Actions & Return Adjustment

### 4.1 Types of Corporate Actions

| Action | Price Effect | Return Effect | Data Source |
|--------|-------------|---------------|-------------|
| Stock split | Price halves/doubles | None (total return unchanged) | CRSP `facpr` |
| Reverse split | Price multiplies | None | CRSP |
| Dividend | Price drops by dividend | Reinvested in `ret` | CRSP `distribtype='D'` |
| Special dividend | Same as dividend | Same | CRSP |
| Spin-off | Price drops by spinoff value | Complex — need subsidiary tracking | CRSP `dlret` or manual |
| Merger | Target delists | Cash/stock consideration | CRSP delisting data |
| Bankruptcy | Price → 0 or recovery | Terminal loss | CRSP `dlret` |

### 4.2 Adjustment Methods

- **CRSP `ret`**: already adjusted for splits and dividends — use directly.
- **Price series**: use `prc` (unadjusted) for current prices; for historical price charts use split-adjusted prices.
- **Total return index**: compound `ret` over time: $TR_t = \prod_{s \le t}(1 + r_s)$.

---

## 5. Data Licensing & Legal Considerations

### 5.1 Types of Licenses

| License Type | Examples | Restrictions |
|--------------|----------|-------------|
| Academic | WRDS (university subscription), Ken French library | Non-commercial use only; no redistribution |
| Commercial display | Bloomberg terminal, Refinitiv Eikon | Per-seat; no bulk export for redistribution |
| Commercial non-display | API feeds (Polygon, Databento) | Per-API-call or per-user fees; redistribution prohibited |
| Redistribution | Index licensing (S&P DJI, MSCI) | Requires separate index license for calculated indices |
| Internal use | Raw data for research/prop trading | Typically allows derived signals but not raw redistribution |

### 5.2 Key Legal Issues

1. **Copyright**: raw prices/facts are generally not copyrightable (Feist v. Rural), but vendor *compilation* and *derived works* (indices, analytics) are. You can use raw CRSP prices but cannot redistribute CRSP's compiled files.
2. **Terms of service**: scraping websites (Yahoo Finance, Google Finance) violates ToS and can create CFAA exposure — use official APIs or licensed feeds.
3. **MNPI (material non-public information)**: using alt-data or expert networks that convey MNPI creates SEC Rule 10b-5 liability. Expert-network transcripts (Gerson Lehrman, GLG) are heavily regulated — assume anything from a private company is MNPI unless public.
4. **GDPR/CCPA**: consumer-level alt-data (credit cards, geolocation) requires privacy compliance; aggregation thresholds help but don't eliminate risk.
5. **Exchange data licensing**: direct exchange feeds require membership or vendor agreements; redistributing tick data is heavily restricted.
6. **Index licensing**: publishing or marketing a fund tracking an index (e.g., S&P 500) requires an index license from the index provider — separate from data licenses.

### 5.3 Best Practices

- **Document provenance**: keep records of what data was licensed, under what terms, and for what purpose.
- **Segregate use**: academic licenses prohibit commercial use — don't mix academic data into commercial strategies.
- **Review vendor contracts**: look for audit rights, termination clauses, and whether derived-data rights are included.
- **Consult counsel**: for alt-data, MNPI, or redistribution questions, get legal review before deployment.

---

## 6. Backtest Bias Taxonomy

Beyond survivorship bias, backtests suffer from multiple systematic biases:

| Bias | Description | Example | Fix |
|------|-------------|---------|-----|
| Look-ahead | Using future information | Final GDP for historical dates | ALFRED vintages |
| Survivorship | Missing dead entities | Delisted stocks | Delisting returns |
| Data mining | Overfitting to historical data | Testing 1000s of strategies | Out-of-sample, multiple testing correction |
| Selection bias | Choosing winners ex-post | Only reporting successful strategies | Pre-registration, full disclosure |
| Transaction cost omission | Ignoring market impact | 100% annual return with daily rebalancing | Include spread, impact, fees |
| Liquidity bias | Assuming infinite liquidity | Small-cap strategy with $1B AUM | Capacity analysis, liquidity filters |
| Regime bias | Fitting to one market regime | Strategy works 2009–2019 but fails 2020 | Regime-conditional testing |
| Corporate action bias | Mishandling splits/dividends | Wrong returns around ex-dates | CRSP `ret` or proper adjustment |
| Index reconstitution bias | Using current index members | S&P 500 backtest with today's constituents | Point-in-time membership |
| Restatement bias | Using restated financials | Compustat values reflect restatements | As-reported data or conservative lags |

### 6.1 Multiple Testing Correction

When testing many strategies, some will appear profitable by chance. Corrections:

- **Bonferroni**: divide significance level by number of tests — conservative.
- **Holm-Bonferroni**: step-down procedure — less conservative.
- **False Discovery Rate (FDR)**: Benjamini-Hochberg — controls expected proportion of false positives.
- **White's Reality Check**: bootstrap-based test for data-snooping bias.
- **Deflated Sharpe Ratio**: adjusts Sharpe for multiple testing and non-normality (Bailey & López de Prado 2014).

## 7. Data Vendor Due Diligence

Before licensing any dataset, conduct due diligence:

| Question | Why It Matters |
|----------|---------------|
| What is the source of the data? | Primary (exchange) vs. secondary (aggregated) vs. estimated |
| How is missing data handled? | Interpolation can create artificial signals |
| Are revisions restated? | Point-in-time integrity |
| What is the survivorship treatment? | Dead entities included? |
| What are the licensing restrictions? | Redistribution, derived works, MNPI |
| What is the update frequency? | Real-time vs. end-of-day vs. monthly |
| What is the historical depth? | Backtest requirements |
| What is the geographic coverage? | Universe completeness |
| What is the point-in-time methodology? | Known-at vs. event-date |
| What are the known limitations? | Vendor documentation |

### 7.1 Vendor Documentation Review

Request and review:

- Methodology white papers
- Sample data files
- Data dictionary
- Update/revision policy
- Known issues/errata
- Licensing agreement draft
- References from existing clients

## 8. Data Quality Assurance Checklist

Before any dataset enters production:

- [ ] Survivorship: does the universe include delisted/dead entities?
- [ ] Point-in-time: are all timestamps `known_at` or `event_date`-aware?
- [ ] Revisions: are macro/fundamental series vintage-preserved?
- [ ] Corporate actions: are splits/dividends/delistings handled?
- [ ] Missing data: is missingness random or systematic (e.g., only surviving firms report)?
- [ ] Cross-vendor consistency: do overlapping datasets agree?
- [ ] License compliance: is use within license terms?
- [ ] Reproducibility: can a third party replicate the dataset from documented sources?

Canonical references: Shumway (1997); Fama & French (1993) for factor methodology; Croushore & Stark (2001) on real-time data; Hasbrouck (2007) for TAQ data quality.
