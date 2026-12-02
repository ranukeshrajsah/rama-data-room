---
title: "Financial Datasets — Master Catalog"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/00_MASTER_DATASET_CATALOG.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Catalog of major financial datasets used in quantitative research: coverage, frequency, cost, access method, and typical uses."
---
# Financial Datasets — Master Catalog

**Status:** Deep (first pass)
**Scope:** Catalog of major financial datasets used in quantitative research: coverage, frequency, cost, access method, and typical uses.

This catalog covers equity, fixed income, derivatives, macro, alternative, and crypto datasets. For each dataset: coverage (asset class, geography, history), frequency, cost, access method, and typical quantitative uses.

---

## 1. Dataset Categories

### 1.1 Commercial Market Data

| Provider | Asset Class | Coverage | Frequency | Cost | Access |
|----------|-------------|----------|-----------|------|--------|
| Bloomberg | All | Global | Tick–daily | $$$$ (terminal ~$24k/yr) | API, terminal |
| Refinitiv (LSEG) | All | Global | Tick–daily | $$$$ | API, Eikon |
| ICE Data | Fixed income, commodities | Global | Tick–daily | $$$ | API |
| S&P Global (Capital IQ) | Fundamentals | US + global | Daily | $$$ | API, web |
| FactSet | All | Global | Tick–daily | $$$$ | API |
| CRSP | US equities | US | Daily | $$ (academic) | WRDS |
| Compustat | US fundamentals | US | Quarterly | $$ (academic) | WRDS |
| TAQ | US trades/quotes | US | Tick | $$ (academic) | WRDS |
| OptionMetrics | US options | US | Daily | $$ (academic) | WRDS |

### 1.2 Public / Free Datasets

| Dataset | Asset Class | Coverage | Frequency | Cost | Access |
|---------|-------------|----------|-----------|------|--------|
| FRED | Macro | US + global | Daily–monthly | Free | API |
| BIS | FX, rates, credit | Global | Monthly–annual | Free | API, SDMX |
| IMF IFS | Macro | Global | Monthly–annual | Free | API |
| World Bank | Macro, development | Global | Annual | Free | API |
| SEC EDGAR | US filings | US | Real-time | Free | API, bulk |
| WRDS | Academic data | US | Daily | Academic | Web |
| Kaggle | Mixed | Mixed | Mixed | Free | Download |
| Yahoo Finance | Equities, FX | US + global | Daily | Free | API (unofficial) |
| Stooq | Equities, FX, futures | Global | Daily | Free | CSV |
| CoinGecko | Crypto | Global | Real-time | Free | API |
| CoinMarketCap | Crypto | Global | Real-time | Free | API |

### 1.3 Exchange Data

| Exchange | Asset Class | Coverage | Frequency | Cost | Access |
|----------|-------------|----------|-----------|------|--------|
| NYSE/Nasdaq | Equities | US | Tick–daily | $$ | Proprietary |
| CME | Futures, options | Global | Tick–daily | $$ | DataMine |
| ICE | Futures, options | Global | Tick–daily | $$ | ICE Data |
| LSE | Equities, fixed income | UK + global | Tick–daily | $$ | LSEG |
| HKEX | Equities, derivatives | HK + China | Tick–daily | $$ | HKEX |
| Binance | Crypto | Global | Tick–daily | Free–$$ | API |
| Coinbase | Crypto | US + global | Tick–daily | Free | API |

### 1.4 Alternative Data

| Data Type | Provider | Coverage | Frequency | Cost | Access |
|-----------|----------|----------|-----------|------|--------|
| Satellite imagery | Orbital Insight, Planet | Global | Daily | $$$ | API |
| Credit card | Second Measure, Yodlee | US | Weekly–monthly | $$$ | API |
| Web scraping | SimilarWeb, Semrush | Global | Daily | $$ | API |
| News sentiment | RavenPack, Bloomberg | Global | Real-time | $$$ | API |
| Social media | StockTwits, Reddit | Global | Real-time | Free–$$ | API |
| Supply chain | Panjiva, ImportGenius | Global | Monthly | $$ | Web |
| Patents | PatSnap, Derwent | Global | Monthly | $$ | Web |
| ESG | MSCI, Sustainalytics | Global | Annual | $$$ | API |

---

## 2. Detailed Dataset Profiles

### 2.1 CRSP (Center for Research in Security Prices)

- **Coverage:** US equities (NYSE, AMEX, Nasdaq) from 1926–present.
- **Frequency:** Daily, monthly.
- **Content:** Prices, returns, dividends, splits, delistings, share counts.
- **Cost:** Free for academic use via WRDS; commercial license available.
- **Access:** WRDS subscription; SAS/Stata/Python/R.
- **Typical uses:** Factor research, event studies, long-run return analysis, index construction.
- **Strengths:** Survivorship-bias-free; longest US equity history; delisting returns included.
- **Weaknesses:** US only; no intraday; no options/fixed income.

### 2.2 Compustat

- **Coverage:** US and global fundamentals from 1950–present.
- **Frequency:** Quarterly, annual.
- **Content:** Income statement, balance sheet, cash flow, segments, footnotes.
- **Cost:** Academic via WRDS; commercial via S&P.
- **Access:** WRDS, WRDS Cloud, direct.
- **Typical uses:** Fundamental analysis, factor construction, earnings prediction, accounting research.
- **Strengths:** Comprehensive; point-in-time available (Compustat Point-in-Time).
- **Weaknesses:** Restatements; look-ahead bias if not using PIT; quarterly frequency.

### 2.3 TAQ (Trade and Quote)

- **Coverage:** US equities tick data from 1993–present (with gaps).
- **Frequency:** Tick (trades and quotes).
- **Cost:** Academic via WRDS; commercial via NYSE/Nasdaq.
- **Access:** WRDS (sample), WRDS Cloud (full), direct exchange.
- **Typical uses:** Market microstructure, high-frequency trading, price discovery, liquidity.
- **Strengths:** Full order book depth; nanosecond timestamps.
- **Weaknesses:** Massive size; requires HPC; US only.

### 2.4 OptionMetrics

- **Coverage:** US equity index and single-stock options from 1996–present.
- **Frequency:** Daily (end-of-day).
- **Content:** Option prices, implied vols, Greeks, open interest.
- **Cost:** Academic via WRDS; commercial via OptionMetrics.
- **Access:** WRDS, direct.
- **Typical uses:** Volatility modeling, option pricing, volatility risk premium.
- **Strengths:** Clean, standardized; includes IvyDB US.
- **Weaknesses:** US only; end-of-day only; no intraday.

### 2.5 Bloomberg Terminal

- **Coverage:** All asset classes, global.
- **Frequency:** Real-time to daily.
- **Cost:** ~$24k/yr per user.
- **Access:** Terminal, B-PIPE API, Bloomberg Data License.
- **Typical uses:** Trading, research, risk management, portfolio analytics.
- **Strengths:** Comprehensive; real-time; Excel integration.
- **Weaknesses:** Expensive; proprietary formats; vendor lock-in.

### 2.6 Refinitiv (LSEG) Eikon/Workspace

- **Coverage:** All asset classes, global.
- **Frequency:** Real-time to daily.
- **Cost:** ~$20k/yr per user.
- **Access:** Workspace, Eikon API, DataScope.
- **Typical uses:** Similar to Bloomberg.
- **Strengths:** Strong in fixed income; good news integration.
- **Weaknesses:** Expensive; proprietary.

### 2.7 FRED (Federal Reserve Economic Data)

- **Coverage:** US and global macro indicators.
- **Frequency:** Daily, weekly, monthly, quarterly, annual.
- **Cost:** Free.
- **Access:** API, web download, pandas_datareader.
- **Content:** Interest rates, inflation, employment, GDP, money supply, financial stress indices.
- **Typical uses:** Macro forecasting, factor timing, regime identification, risk premia.
- **Strengths:** Free; well-documented; API access.
- **Weaknesses:** US-centric; revisions; no financial market microstructure.

### 2.8 SEC EDGAR

- **Coverage:** US public company filings (10-K, 10-Q, 8-K, proxy).
- **Frequency:** Real-time (as filed).
- **Cost:** Free.
- **Access:** EDGAR API, bulk downloads, Python libraries (edgartools, sec-edgar-downloader).
- **Typical uses:** Fundamental analysis, NLP on filings, event studies, governance research.
- **Strengths:** Free; comprehensive; machine-readable (XBRL).
- **Weaknesses:** US only; text-heavy; requires NLP for unstructured data.

### 2.9 BIS (Bank for International Settlements)

- **Coverage:** Global FX, interest rates, credit, property prices.
- **Frequency:** Monthly, quarterly, annual.
- **Cost:** Free.
- **Access:** SDMX API, web download.
- **Content:** Policy rates, exchange rates, credit-to-GDP gaps, debt service ratios.
- **Typical uses:** Global macro, FX modeling, financial stability indicators.
- **Strengths:** Free; authoritative; long history.
- **Weaknesses:** Aggregated; no security-level data.

### 2.10 IMF IFS (International Financial Statistics)

- **Coverage:** Global macro indicators.
- **Frequency:** Monthly, quarterly, annual.
- **Cost:** Free.
- **Access:** API, bulk download.
- **Content:** GDP, inflation, exchange rates, interest rates, trade, government finance.
- **Typical uses:** Emerging market analysis, FX modeling, macro forecasting.
- **Strengths:** Free; comprehensive global coverage.
- **Weaknesses:** Aggregated; revisions; no market microstructure.

### 2.11 World Bank

- **Coverage:** Global development indicators.
- **Frequency:** Annual.
- **Cost:** Free.
- **Access:** API, bulk download.
- **Content:** GDP, poverty, education, health, governance indicators.
- **Typical uses:** Country risk, ESG, macro development.
- **Strengths:** Free; long history; comprehensive.
- **Weaknesses:** Annual; aggregated; slow updates.

### 2.12 WRDS (Wharton Research Data Services)

- **Coverage:** Academic datasets (CRSP, Compustat, TAQ, OptionMetrics, etc.).
- **Frequency:** Daily.
- **Cost:** Academic subscription (free for many universities).
- **Access:** Web, SAS, Stata, R, Python.
- **Typical uses:** Academic research, factor models, empirical asset pricing.
- **Strengths:** Comprehensive; free for academics; clean data.
- **Weaknesses:** Academic only; US-centric; no real-time.

### 2.13 Kaggle Finance Datasets

- **Coverage:** Mixed (stocks, crypto, forex, economic indicators).
- **Frequency:** Daily.
- **Cost:** Free.
- **Access:** Download, Kaggle API.
- **Typical uses:** ML experiments, education, proof-of-concept.
- **Strengths:** Free; easy access; diverse.
- **Weaknesses:** Quality varies; no point-in-time guarantees; survivorship bias; limited history.

### 2.14 Yahoo Finance / Stooq

- **Coverage:** Equities, ETFs, FX, indices, crypto.
- **Frequency:** Daily (with intraday for some).
- **Cost:** Free.
- **Access:** `yfinance`, `pandas_datareader`, CSV download.
- **Typical uses:** Backtesting, quick analysis, education.
- **Strengths:** Free; easy API; broad coverage.
- **Weaknesses:** Unofficial; rate limits; data quality issues; no survivorship bias correction.

### 2.15 CoinGecko / CoinMarketCap

- **Coverage:** Crypto assets, exchanges, markets.
- **Frequency:** Real-time.
- **Cost:** Free (rate-limited) or paid API.
- **Access:** REST API.
- **Content:** Prices, volumes, market cap, supply, on-chain metrics.
- **Typical uses:** Crypto analysis, portfolio tracking, DeFi research.
- **Strengths:** Free; comprehensive; real-time.
- **Weaknesses:** No historical tick data; API limits; aggregation only.

### 2.16 Binance / Coinbase APIs

- **Coverage:** Crypto trading pairs.
- **Frequency:** Real-time (tick), daily.
- **Cost:** Free (rate limits) or paid.
- **Access:** REST/WebSocket API.
- **Content:** Trades, order book, OHLCV, funding rates.
- **Typical uses:** Crypto trading, market microstructure, arbitrage.
- **Strengths:** Real-time; tick data; free.
- **Weaknesses:** Exchange-specific; API limits; no fundamentals.

---

## 3. Data Quality and Point-in-Time Issues

### 3.1 Survivorship Bias

- **Problem:** Datasets exclude delisted companies; overstates returns.
- **Solution:** Use CRSP/Compustat with delisting returns; include dead companies.

### 3.2 Look-Ahead Bias

- **Problem:** Using data not available at decision time (e.g., restated earnings).
- **Solution:** Use point-in-time databases (Compustat PIT, Bloomberg Point-in-Time).

### 3.3 Restatement Bias

- **Problem:** Companies restate financials; historical data changes.
- **Solution:** Use as-first-reported data; Compustat PIT.

### 3.4 Microstructure Noise

- **Problem:** Bid-ask bounce, discreteness, asynchronous trading.
- **Solution:** Use TAQ for intraday; apply noise-robust estimators (pre-averaging, TSRV).

### 3.5 Corporate Actions

- **Problem:** Splits, dividends, spinoffs affect returns.
- **Solution:** Use total return indices; adjust prices; CRSP includes all actions.

---

## 4. Access Methods Comparison

| Method | Latency | Cost | Coverage | Best For |
|--------|---------|------|----------|----------|
| Terminal (Bloomberg, Refinitiv) | Real-time | $$$$ | All | Trading, research |
| API (direct) | Real-time | $$ | Varies | Production systems |
| WRDS | Daily | Academic | US equities, options | Academic research |
| FRED/BIS/IMF | Daily–monthly | Free | Macro | Macro analysis |
| EDGAR | Real-time | Free | US filings | Fundamentals, NLP |
| Kaggle/Yahoo | Daily | Free | Mixed | Education, backtesting |
| Exchange APIs | Real-time | Free–$$ | Crypto/futures | HFT, crypto |

## 5. Recommended Dataset Stack by Use Case

### 5.1 Equity Factor Research

- **Core:** CRSP + Compustat via WRDS.
- **Options:** OptionMetrics for volatility.
- **Alternative:** Kaggle/Yahoo for quick tests.

### 5.2 Fixed Income

- **Core:** ICE Data, Bloomberg, Refinitiv.
- **Free:** FRED (yields), BIS (credit).
- **Academic:** TRACE (via WRDS for corporates).

### 5.3 Macro / Global

- **Core:** FRED, BIS, IMF IFS, World Bank.
- **Market:** Bloomberg, Refinitiv for market-implied data.

### 5.4 Crypto

- **Core:** Binance/Coinbase APIs for prices; CoinGecko for metadata.
- **On-chain:** Glassnode, CryptoQuant, Dune Analytics.

### 5.5 High-Frequency / Microstructure

- **Core:** TAQ via WRDS, exchange direct feeds.
- **Commercial:** Bloomberg B-PIPE, Refinitiv Tick History.

### 5.6 Alternative Data

- **Satellite:** Planet, Orbital Insight.
- **Credit card:** Second Measure, Yodlee.
- **News:** RavenPack, Bloomberg News.
- **Social:** StockTwits, Reddit (via API).

## 6. Data Governance and Compliance

- **Regulatory:** MiFID II requires transaction reporting; MAR prohibits insider trading; GDPR for personal data.
- **Vendor contracts:** Redistribution restrictions; usage limits; audit rights.
- **Internal:** Data lineage, quality checks, point-in-time snapshots, access controls.

## 7. Implementation Notes

- **Python:** `pandas_datareader` (FRED, Yahoo), `yfinance`, `sec-edgar-downloader`, `wrds` (Python), `ccxt` (crypto exchanges), `web3.py` (on-chain).
- **Storage:** Parquet for columnar; DuckDB for analytics; kdb+ for tick data; ClickHouse for time-series.
- **Validation:** Cross-check with multiple sources; check for gaps; verify corporate actions; backfill missing data.
