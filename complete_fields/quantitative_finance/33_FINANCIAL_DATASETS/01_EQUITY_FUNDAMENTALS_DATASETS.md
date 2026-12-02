---
title: "Financial Datasets — Equity and Fundamentals"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/01_EQUITY_FUNDAMENTALS_DATASETS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "US and global equity datasets: prices, returns, fundamentals, ownership, corporate actions, and alternative equity data."
---
# Financial Datasets — Equity and Fundamentals

**Status:** Deep
**Scope:** US and global equity datasets: prices, returns, fundamentals, ownership, corporate actions, and alternative equity data.

---

## 1. US Equity Market Data

### 1.1 CRSP (Center for Research in Security Prices)

- **Coverage:** NYSE, AMEX, Nasdaq from 1926–present.
- **Frequency:** Daily, monthly.
- **Content:**
  - Prices (bid/ask, close, open, high, low).
  - Returns (price return, total return, delisting return).
  - Dividends, splits, spinoffs.
  - Share counts, market cap.
  - Tickers, permno, cusip.
- **Cost:** Free for academic via WRDS; commercial license via CRSP.
- **Access:** WRDS (SAS/Stata/Python/R), direct.
- **Strengths:** Survivorship-bias-free; includes delistings; longest history.
- **Weaknesses:** US only; no intraday; no options.

### 1.2 Compustat

- **Coverage:** US and global fundamentals from 1950–present.
- **Frequency:** Quarterly, annual.
- **Content:**
  - Income statement, balance sheet, cash flow.
  - Segments, footnotes, XBRL.
  - Point-in-time (PIT) available.
- **Cost:** Academic via WRDS; commercial via S&P Capital IQ.
- **Access:** WRDS, WRDS Cloud, direct.
- **Strengths:** Comprehensive; PIT available; global coverage.
- **Weaknesses:** Restatements; quarterly; no market data.

### 1.3 TAQ (Trade and Quote)

- **Coverage:** US equities tick data from 1993–present.
- **Frequency:** Tick (trades and quotes).
- **Content:**
  - Trade prices, volumes, timestamps.
  - Bid/ask quotes, depths, exchanges.
- **Cost:** Academic via WRDS; commercial via NYSE/Nasdaq.
- **Access:** WRDS sample, WRDS Cloud full, direct exchange.
- **Strengths:** Full order book; nanosecond timestamps.
- **Weaknesses:** Massive size; US only; requires HPC.

### 1.4 OptionMetrics IvyDB

- **Coverage:** US equity options from 1996–present.
- **Frequency:** Daily (end-of-day).
- **Content:**
  - Option prices, implied vols, Greeks.
  - Open interest, volume, underlying prices.
- **Cost:** Academic via WRDS; commercial via OptionMetrics.
- **Access:** WRDS, direct.
- **Typical uses:** Volatility modeling, volatility risk premium, option pricing.

### 1.5 TRACE (Corporate Bonds)

- **Coverage:** US corporate bond trades from 2002–present.
- **Frequency:** Tick (trade-level).
- **Cost:** Academic via WRDS; commercial via FINRA.
- **Access:** WRDS.
- **Typical uses:** Credit spreads, liquidity, corporate bond pricing.

### 1.6 MSRB (Municipal Bonds)

- **Coverage:** US municipal bond trades.
- **Frequency:** Tick.
- **Cost:** Free (EMMA).
- **Access:** EMMA, WRDS.

---







## 2. Global Equity Data

### 2.1 S&P Global (Capital IQ)

- **Coverage:** Global equities, fundamentals, M&A, IPOs.
- **Frequency:** Daily, quarterly.
- **Cost:** Commercial (~$10k+/yr).
- **Access:** API, web, Excel.
- **Strengths:** Global coverage; comprehensive fundamentals; point-in-time.

### 2.2 FactSet

- **Coverage:** Global equities, estimates, ownership.
- **Frequency:** Daily, quarterly.
- **Cost:** Commercial (~$10k+/yr).
- **Access:** API, web, Excel.
- **Strengths:** Estimates; ownership; analytics.

### 2.3 Bloomberg Equity

- **Coverage:** Global equities, real-time.
- **Frequency:** Real-time, daily.
- **Cost:** Bloomberg terminal (~$24k/yr).
- **Access:** Terminal, B-PIPE, Data License.
- **Strengths:** Real-time; comprehensive; news integration.

### 2.4 Refinitiv/LSEG Equity

- **Coverage:** Global equities, real-time.
- **Frequency:** Real-time, daily.
- **Cost:** Refinitiv terminal (~$20k/yr).
- **Access:** Workspace, Eikon API, DataScope.
- **Strengths:** Fixed income integration; news.

### 2.5 Exchange Data (Direct)

- **NYSE/Nasdaq:** US equities, tick data.
- **LSE:** UK and international equities.
- **HKEX:** Hong Kong and China A-shares.
- **TSE:** Japan equities.
- **Cost:** Proprietary; varies by exchange.
- **Access:** Direct exchange feeds, data vendors.

---

## 3. Ownership and Insider Data

### 3.1 13F Filings

- **Coverage:** US institutional holdings, quarterly.
- **Cost:** Free (SEC EDGAR).
- **Access:** EDGAR API, bulk download.
- **Typical uses:** Institutional ownership, herding, smart money.

### 3.2 Form 4 (Insider Trading)

- **Coverage:** US insider transactions, real-time.
- **Cost:** Free (SEC EDGAR).
- **Access:** EDGAR API.
- **Typical uses:** Insider sentiment, event studies.

### 3.3 Proxy Statements (DEF 14A)

- **Coverage:** Executive compensation, governance.
- **Cost:** Free (SEC EDGAR).
- **Access:** EDGAR API.
- **Typical uses:** Governance research, compensation analysis.

### 3.4 Commercial Ownership Data

- **Bloomberg:** Institutional holdings, insider transactions.
- **FactSet:** Ownership, estimates.
- **Refinitiv:** Ownership, ESG.
- **Cost:** Commercial.

---

## 4. Alternative Equity Data

### 4.1 Earnings Transcripts

- **Providers:** Bloomberg, Refinitiv, S&P Capital IQ, Seeking Alpha.
- **Coverage:** Quarterly earnings calls, conference calls.
- **Cost:** Commercial or free (web).
- **Typical uses:** NLP sentiment, earnings surprise, guidance analysis.

### 4.2 News and Sentiment

- **Providers:** RavenPack, Bloomberg News, Refinitiv News, GDELT.
- **Coverage:** Global news, real-time.
- **Cost:** Commercial or free (GDELT).
- **Typical uses:** Sentiment analysis, event detection, risk monitoring.

### 4.3 Social Media

- **Providers:** StockTwits, Reddit, Twitter/X, Seeking Alpha.
- **Coverage:** Retail investor sentiment.
- **Cost:** Free–commercial.
- **Typical uses:** Retail sentiment, meme stock detection, sentiment factors.

### 4.4 Web Traffic

- **Providers:** SimilarWeb, Semrush, Alexa (defunct).
- **Coverage:** Website traffic, app downloads.
- **Cost:** Commercial.
- **Typical uses:** Consumer demand proxy, e-commerce tracking.

### 4.5 Satellite Imagery

- **Providers:** Planet, Orbital Insight, RS Metrics.
- **Coverage:** Retail parking lots, factory activity, agriculture.
- **Cost:** Commercial.
- **Typical uses:** Alternative data for retail, commodities, supply chain.

### 4.6 Credit Card Data

- **Providers:** Second Measure, Yodlee, Earnest Research.
- **Coverage:** US consumer spending.
- **Cost:** Commercial.
- **Typical uses:** Consumer demand, earnings prediction.

### 4.7 Supply Chain

- **Providers:** Panjiva, ImportGenius, ImportYeti.
- **Coverage:** Global trade data.
- **Cost:** Commercial.
- **Typical uses:** Supply chain analysis, revenue prediction.

---

## 5. Index and Benchmark Data

### 5.1 S&P Indices

- **S&P 500, S&P 1500, S&P Global.**
- **Cost:** Commercial; some free via FRED/Yahoo.
- **Access:** S&P website, Bloomberg, Refinitiv.

### 5.2 MSCI Indices

- **MSCI World, MSCI EAFE, MSCI Emerging Markets.**
- **Cost:** Commercial.
- **Access:** MSCI website, Bloomberg.

### 5.3 FTSE/Russell

- **FTSE 100, Russell 3000.**
- **Cost:** Commercial; some free.
- **Access:** FTSE Russell, Bloomberg.

### 5.4 CRSP Indices

- **CRSP value-weighted market index.**
- **Cost:** Free via WRDS.
- **Access:** WRDS.

---

## 6. Corporate Actions and Adjustments

### 6.1 Dividends

- **CRSP:** Monthly dividends, special dividends.
- **Compustat:** Dividend history, payout ratios.
- **Bloomberg/Refinitiv:** Real-time corporate actions.

### 6.2 Splits and Spinoffs

- **CRSP:** Split factors, spinoff adjustments.
- **Compustat:** Corporate actions history.

### 6.3 Delistings

- **CRSP:** Delisting returns, delisting codes.
- **Critical for:** Survivorship-bias-free backtests.

---

## 7. Data Quality and Bias

### 7.1 Survivorship Bias

- **Problem:** Delisted companies excluded; overstates returns.
- **Solution:** CRSP includes delistings; use total return indices.

### 7.2 Look-Ahead Bias

- **Problem:** Using restated data; earnings announced after period end.
- **Solution:** Point-in-time data (Compustat PIT, Bloomberg PIT).

### 7.3 Restatement Bias

- **Problem:** Companies restate financials; historical data changes.
- **Solution:** As-first-reported data; PIT databases.

### 7.4 Corporate Action Bias

- **Problem:** Incorrect adjustment for splits, dividends.
- **Solution:** Use adjusted prices; verify with multiple sources.

---

## 8. Implementation Notes

- **Python:** `pandas_datareader` (Yahoo, FRED), `yfinance`, `wrds` (Python), `pandas` for CRSP/Compustat via WRDS.
- **Storage:** Parquet for prices; DuckDB for fundamentals; kdb+ for tick data.
- **Validation:** Cross-check returns with index; verify corporate actions; check for gaps.
- **Performance:** Use `polars` or `duckdb` for large datasets; vectorize operations.
