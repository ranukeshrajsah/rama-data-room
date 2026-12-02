---
title: "WRDS Sub-Databases — Deep Dive"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/05_WRDS_DATABASES_DEEP_DIVE.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Detailed catalog of Wharton Research Data Services (WRDS) databases used in academic and practitioner quantitative research: coverage, schema highlights, access patterns, and canonical uses."
---
# WRDS Sub-Databases — Deep Dive

**Status:** Deep (first pass)
**Scope:** Detailed catalog of Wharton Research Data Services (WRDS) databases used in academic and practitioner quantitative research: coverage, schema highlights, access patterns, and canonical uses.

WRDS is the dominant academic subscription platform for US financial data. Access is typically licensed through universities; each university has its own subscription tier, so the availability of any given database varies. This file details the databases that matter most for quantitative finance research. For a high-level comparison, see `00_MASTER_DATASET_CATALOG.md`.

---







## 1. CRSP — Center for Research in Security Prices

### 1.1 Overview

CRSP is the canonical source for US equity prices, maintained by the University of Chicago Booth School of Business. It is the database against which most academic asset-pricing results are validated — Fama–French factors, momentum, value, size, profitability, and investment effects are all computed on CRSP price data merged with Compustat fundamentals.

### 1.2 Tables of Interest

| Table | Frequency | Content |
|-------|-----------|---------|
| `crsp.dsf` | Daily | Daily stock file: returns, prices, volume, shares outstanding, distribution codes, delisting returns |
| `crsp.msf` | Monthly | Monthly stock file: monthly returns, prices, market cap components |
| `crsp.tfz` | Daily | Treasury bond zero-coupon yield curve (monthly in `tfz` vintage) |
| `crsp.mf` | Monthly | Mutual fund returns and characteristics |
| `crsp.port_daily` / `port` | Daily/Monthly | Pre-built portfolios (value-weighted, equal-weighted, NYSE/AMEX/Nasdaq breakouts) |

### 1.3 Key Fields and Pitfalls

- **`ret` / `retx`**: `ret` is the total return including dividends; `retx` excludes distributions. For total-return analysis use `ret`; `retx` is useful for isolating price moves. CRSP adjusts for splits and dividends via distribution codes (`distribtype`, `distribcode`).
- **Delisting bias**: `dsfhc`/`dshrdel`/`dlret` handle delisting returns. A research program that silently drops delisted stocks introduces survivorship bias of order 0.3–0.5% per year in US equities (Shumway, 1997). Always include `dlret`.
- **Share codes**: `shrcd` distinguishes NYSE/AMEX/Nasdaq/OTC listings (codes 10/11/12/13 for common stocks). Restricting to `shrcd IN (10,11,12)` is standard.
- **`permno`**: CRSP's permanent identifier, stable across name changes and mergers — the join key to Compustat via `crsp.ccm_linktable`.

### 1.4 Linkage Tables

- `crsp.ccm_linktable`: maps `permno` ↔ `gvkey` (Compustat) with link types (`linktype`, `linkprim`) and validity dates. `linktype='LU'` (used in link, primary) is the standard.
- `crsp.aizidence`: CRSP–IBES link.

---

## 2. Compustat — Fundamentals

### 2.1 Overview

Compustat North America (via WRDS table `comp.fundq` / `comp.funda`) provides point-in-time quarterly and annual fundamentals for US public companies. It is the standard input for Fama–French factor construction (book equity `ceqq`, profitability `ib`, investment `at`) and for accounting-based anomaly research.

### 2.2 Tables

| Table | Frequency | Content |
|-------|-----------|---------|
| `comp.fundq` | Quarterly | Income statement, balance sheet, cash flow, shares outstanding |
| `comp.funda` | Annual | Same, annualized |
| `comp.seg` | — | Segment-level data |
| `comp.names` / `comp.company` | — | Company names, SIC/NAICS, tickers, country |

### 2.3 Point-in-Time Issues

- Compustat reports reflect **as-filed** values but the reporting lag is not uniform. Standard practice: lag fundamentals by at least one quarter (or use `datadate` + ~60 days) before merging with returns to avoid look-ahead. The canonical merge in Fama–French sorts uses June 30 fiscal-year-end portfolios formed with data available by June of the following year.
- `indfmt='INDL'` restricts to industrial-format firms (excludes banks/insurers whose balance sheets are not comparable for book-to-market).
- Data items are Xpressfeed mnemonics: `ceqq` (common equity), `ib` (income before extraordinary items), `at` (total assets), `act` (current assets), `che` (cash), `dlc`/`dltt` (debt), `csho`/`cshpri` (shares).

### 2.4 International Compustat

`comp_global`/`compna` variants extend coverage; WRDS also carries Compustat Global via separate tables for non-US firms. Currency and GAAP differences require normalization.

---

## 3. IBES — Institutional Brokers' Estimate System

### 3.1 Overview

IBES (I/B/E/S, now part of LSEG) provides analyst earnings and sales estimates, actuals, recommendations, and detail history for US and global equities. It is the standard dataset for earnings-surprise research (post-earnings-announcement drift), forecast-dispersion studies, and recommendation-change anomalies.

### 3.2 Tables

| Table | Content |
|-------|---------|
| `ibes.statsum` / `ibes.statsumu` | Summary statistics: mean, median, high/low, std dev of estimates by period (FQ1, FQ2, CY1, …) and statistic code |
| `ibes.det` / `ibes.detail` | Individual analyst estimates — broker-level detail |
| `ibes.rec` / `ibes.act` | Recommendations and actual reported values |
| `ibes.id` | Company identifiers and fiscal calendars |

### 3.3 Key Conventions

- Period codes: `FQ1–FQ4` (fiscal quarters), `FY0/FY1` (fiscal years), `CQ1–CQ4`, `CY0/CY1` (calendar). Fiscal-year labeling relative to announcement date matters for look-ahead control.
- `statpers` codes encode forecast horizon; `measure` codes distinguish EPS vs. sales vs. EBIT vs. dividends vs. cash flow.
- **Look-ahead**: consensus values are timestamped (`statpers` + announcement dates); naive use of the latest consensus for historical dates is a classic leakage. The `ibes` summary files are point-in-time by construction if you filter on `pnum`/`statpers` correctly.
- Unadjusted vs. adjusted: EPS estimates are on a split-adjusted basis; verify `adjflag` before merging with prices.

---

## 4. TAQ — Trades and Quotes

### 4.1 Overview

TAQ (Trade and Quote) provides every trade and best-quote update for NYSE, Nasdaq, and Amex-listed securities — the canonical dataset for market-microstructure research: bid-ask spreads, price impact, order flow, liquidity measures, and high-frequency factor construction.

### 4.2 Files

| File | Content |
|------|---------|
| `taq.ctm` / daily CTA/UTP files | Consolidated trades |
| Quote files | National best bid/offer (NBBO) updates |
| `taq.daily` summary | Pre-computed daily aggregates |

### 4.3 Practical Issues

- Volume is enormous (terabytes). Research workflows typically preprocess with `WRDS SAS`/Python or use pre-aggregated products like the WRDS "Daily TAQ Indicators" (from the Wharton IT teams) or the `taq` sample files.
- Quote data require cleaning: crossed/locked markets, out-of-sequence timestamps, and exchange codes. Standard filters drop quotes with negative spreads, spreads > some multiple of price, and timestamps outside regular hours depending on the study.
- Time stamps are exchange-local then normalized; use `time_m` (milliseconds since midnight) consistently.
- Typical derived measures: effective/quoted spread, Roll (1984) and Corwin–Schultz spread estimators, Amihud illiquidity $\lambda = |r_t|/\text{DVOL}_t$, Hasbrouck information share, Kyle's $\lambda$.

---

## 5. OptionMetrics IvyDB

### 5.1 Overview

IvyDB US provides end-of-day option prices, implied volatilities, Greeks, and open interest for US-listed options — the standard dataset for volatility-surface research, variance-risk-premium estimation, and option-implied information studies.

### 5.2 Tables

| Table | Content |
|-------|---------|
| `opprcd` | Option price records: bid/ask, volume, open interest, implied vol, Greeks (delta, gamma, theta, vega) |
| `idxcd` | Index of securities and options |
| `proput` / option type flags | Call/put classification |
| `volatility` surfaces | Interpolated implied-vol grids |

### 5.3 Key Points

- IvyDB computes implied vols using a standardized methodology (binomial tree + smoothing) — useful but not identical to vendor marks.
- Use near-the-money, near-term options for volatility studies; filter by moneyness $|\log(S/K)|$ and days to expiry.
- The variance risk premium literature (Bollerslev–Tauchen–Zhou 2009) uses OptionMetrics to construct the model-free implied variance:
$$\sigma^2_{MF,t,T} = \frac{2e^{rT}}{T}\left[\int_0^{F_t} \frac{P(K)}{K^2}\,dK + \int_{F_t}^{\infty} \frac{C(K)}{K^2}\,dK\right] - \frac{1}{T}\left(\frac{F_t}{S_t}-1\right)^2$$

---

## 6. TRACE — Corporate Bond Transactions

### 6.1 Overview

TRACE (Trade Reporting and Compliance Engine, FINRA) reports all US corporate bond transactions since 2002 (investment grade; high yield since 2005). Available via WRDS as `fi.trace_enhanced` and related tables — the canonical dataset for corporate bond liquidity, price discovery, and credit-spread research.

### 6.2 Tables and Fields

- `trace_enhanced`: individual transactions with CUSIP/ISIN, price, yield, volume, trade direction flags (customer buy/sell, interdealer), and FINRA-reported dissemination flags.
- Linkage to `comp.fundq`/`comp.company` via issuer identifiers for issuer-level aggregation.

### 6.3 Key Issues

- **Dealer intermediation**: a large fraction of volume is interdealer; customer trades are the informative subset for liquidity studies.
- Trade-direction inference is imperfect pre-2003 and noisy thereafter; use the `trdsubtype`/`cntrparty` flags when available.
- Daily aggregates (`trace_daily`) are the practical entry point; intraday analysis requires careful filtering of outliers and matrix prices.
- TRACE also covers agency debentures, CMOs, and some structured products — restrict `security_type` codes for clean corporate samples.

---

## 7. MARKIT / S&P Leveraged Loan and CDS Data

### 7.1 Leveraged Loans

S&P Leveraged Commentary & Data (LCD, now part of S&P Global Market Intelligence) covers US leveraged loan origination, pricing, and performance — key for leveraged-loan indices (S&P/LSTA), CLO research, and private-credit benchmarking. WRDS table `markit.*` / vendor feeds provide facility-level data: spread, OID, covenant-lite flags, amendment history.

### 7.2 CDS Data

Credit default swap data (Markit CDS pricing, now S&P) provides daily CDS spreads and standard-coupon conventions for single-name and index CDS — the input for credit-spread term-structure research and for credit triangle analyses relating CDS spreads to bond spreads and equity vol.

### 7.3 Complementary Datasets

- `comp`/`crsp` for equity-side credit signals.
- FRED's ICE BofA OAS series for broad credit indices (free alternative to proprietary OAS).

---

## 8. Access and Usage Notes

| Database | WRDS Library | Typical Subscription | Primary Users |
|----------|-------------|---------------------|---------------|
| CRSP | `crsp` | Standard | All equity research |
| Compustat | `comp` | Standard | Fundamentals, factors |
| IBES | `ibes` | Often separate | Earnings/analyst studies |
| TAQ | `taq` | Often separate (costly) | Microstructure/HFT |
| OptionMetrics | `optionm` | Often separate | Volatility/derivatives |
| TRACE | `fi`/`trace` | Often separate | Fixed income |
| Markit | `markit`/`spglobal` | Vendor-specific | Credit/loans |

WRDS queries run through PostgreSQL (or SAS/Python interfaces on some tables). Best practice: prototype in WRDS Cloud (Snowflake-backed) for large tables like TAQ; export to parquet/Arrow for local iteration. Always cache raw pulls — WRDS query quotas and queue times punish repeated full-table scans.

## 9. Additional WRDS Databases

Beyond the core seven, WRDS hosts several databases that matter for specialized research:

| Database | Library | Content | Typical Use |
|----------|---------|---------|-------------|
| FISD (Fixed Income Securities) | `fi` | US corporate/municipal bond reference + prices | Bond-level fixed income research |
| Mergent | `mergent` | Company filings, M&A transactions, IPOs | Event studies, corporate actions |
| Compustat Global | `comp_global` | Non-US fundamentals | International equity research |
| OptionMetrics Europe | `optionm` | European options | Volatility surface (non-US) |
| TAQ NYSE/Nasdaq splits | `taq` | Exchange-specific TAQ partitions | Microstructure by venue |
| CRSP Mutual Funds | `crsp` (`mf`) | Mutual fund returns/holdings | Fund performance, style analysis |
| TASS / HFR (hedge funds) | `tass`, `hfr` | Hedge fund returns, survivorship-bias-adjusted | Hedge fund factor models |
| Capital IQ via WRDS | `capital_iq` | Company financials, M&A, IPO | Event-driven research |
| Thomson Reuters (now LSEG) | `tr` | News, filings, fundamentals | Text/NLP research |
| OptionMetrics IvyDB | `optionm` | US options (see §5) | Volatility research |

### 9.1 Hedge Fund Databases — A Survivorship Note

HFR and TASS are valuable precisely because they include **dead funds** — the databases' primary selling point is survivorship-bias-free hedge fund returns. Most commercial hedge fund databases (e.g., Morningstar, Eurekahedge) understate the true failure rate. When using HFR/TASS, verify the `graveyard` flag is included in your universe construction.

### 9.2 WRDS Cloud vs. Classic WRDS

- **Classic WRDS**: PostgreSQL + SAS/Python interfaces; good for moderate queries; queue times on large tables.
- **WRDS Cloud (Snowflake)**: serverless compute; much faster for TAQ/OptionMetrics-scale data; pay-per-query pricing; supports Python/R/SQL notebooks.
- **Best practice**: use WRDS Cloud for initial exploration and heavy aggregation; export results to local Parquet for iterative modeling.

## 10. WRDS Data Products Beyond Raw Tables

WRDS also offers pre-computed research products:

- **Fama–French factors**: pre-built factor returns (market, SMB, HML, RMW, CMA, momentum) — free on Ken French's site but also on WRDS for convenience.
- **OptionMetrics volatility surfaces**: pre-interpolated IV grids by delta/tenor.
- **CRSP index returns**: pre-built value-weighted and equal-weighted index series.
- **TAQ daily indicators**: pre-computed daily spread/impact measures.
- **Compustat point-in-time**: some tables include `pdate` (point-in-time date) for as-reported fundamentals.

Canonical references: Shumway (1997, *Journal of Finance*) on delisting bias; Fama–French (1993, 2015) for factor construction methodology; Hasbrouck (2007, *Empirical Market Microstructure*) for TAQ usage; WRDS documentation at wrds-www.wharton.upenn.edu.
