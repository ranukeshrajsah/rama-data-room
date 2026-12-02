---
title: "Financial Datasets — Fixed Income, Derivatives, and Macro"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/02_FIXED_INCOME_DERIVATIVES_MACRO_DATASETS.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Bond data, interest rate derivatives, FX, commodities, macro/official statistics, and central bank data."
---
# Financial Datasets — Fixed Income, Derivatives, and Macro

**Status:** Deep
**Scope:** Bond data, interest rate derivatives, FX, commodities, macro/official statistics, and central bank data.

---

## 1. Fixed Income Data

### 1.1 US Treasury Data

- **Sources:** US Treasury (treasurydirect.gov), FRED, Bloomberg, Refinitiv.
- **Coverage:** Bills, notes, bonds, TIPS, FRNs.
- **Frequency:** Daily yields, auction results, monthly outstanding.
- **Cost:** Free (Treasury, FRED); commercial (Bloomberg).
- **Access:** API, CSV download, web.
- **Content:** Yield curve (daily), auction results, holdings, foreign/international.
- **Typical uses:** Yield curve modeling, duration/convexity, macro analysis.

### 1.2 Corporate Bonds

- **TRACE (FINRA):** US corporate bond trades.
- **Coverage:** Investment grade, high yield, from 2002–present.
- **Frequency:** Tick (trade-level).
- **Cost:** Free (FINRA); academic via WRDS; commercial via ICE Data/Bloomberg.
- **Access:** FINRA website, WRDS, Bloomberg.
- **Content:** Trade prices, yields, volumes, CUSIP, ratings.
- **Typical uses:** Credit spreads, liquidity, corporate bond pricing.

### 1.3 Municipal Bonds

- **EMMA (MSRB):** US municipal bond trades, disclosures.
- **Coverage:** All US municipal bonds.
- **Frequency:** Real-time trades, monthly disclosures.
- **Cost:** Free.
- **Access:** EMMA website, API.
- **Typical uses:** Muni bond pricing, tax analysis, credit research.

### 1.4 International Bonds

- **Sources:** Bloomberg, Refinitiv, ICE Data, local exchanges.
- **Coverage:** Global government and corporate bonds.
- **Frequency:** Daily, tick.
- **Cost:** Commercial.
- **Access:** API, terminal.
- **Content:** Prices, yields, spreads, ratings, covenants.

### 1.5 Securitized Products

- **Sources:** Bloomberg, Refinitiv, Intex, Trepp.
- **Coverage:** MBS, ABS, CMBS, CLOs, RMBS.
- **Frequency:** Daily, monthly.
- **Cost:** Commercial.
- **Content:** Cash flows, prepayments, delinquencies, ratings.
- **Typical uses:** Structured finance, prepayment modeling, credit risk.

---


## 2. Interest Rate Derivatives

### 2.1 Swaps

- **Sources:** Bloomberg, Refinitiv, ICE Data, CME.
- **Coverage:** IRS, OIS, cross-currency swaps.
- **Frequency:** Daily, tick.
- **Content:** Fixed rates, floating indices, notional, maturity.
- **Typical uses:** Yield curve construction, swaption pricing, XVA.

### 2.2 Futures and Options

- **CME:** Eurodollar, SOFR, Treasury futures, options.
- **ICE:** Short sterling, SONIA, Euribor futures.
- **Coverage:** Global rates.
- **Frequency:** Tick, daily.
- **Cost:** Commercial (CME DataMine, ICE Data).
- **Access:** Exchange direct, data vendors.
- **Content:** Prices, volumes, open interest, implied vols.

### 2.3 Caps and Floors

- **Sources:** Bloomberg, Refinitiv, broker quotes.
- **Coverage:** LIBOR/SOFR caps, floors, collars.
- **Frequency:** Daily.
- **Content:** Strikes, premiums, implied vols.
- **Typical uses:** Volatility surface calibration, exotic rates options.

---

## 3. FX Data

### 3.1 Spot and Forwards

- **Sources:** Bloomberg, Refinitiv (WM/Reuters fixings), ECB, BIS.
- **Coverage:** G10, EM, crypto-fiat pairs.
- **Frequency:** Real-time, daily fixings.
- **Cost:** Free (ECB, BIS); commercial (Bloomberg, Refinitiv).
- **Content:** Spot rates, forward points, NDFs, fixings.
- **Typical uses:** FX modeling, carry trade, hedging, macro analysis.

### 3.2 FX Options

- **Sources:** Bloomberg, Refinitiv, CLS, broker quotes.
- **Coverage:** Vanilla, barrier, exotic options.
- **Frequency:** Daily, real-time.
- **Content:** Strikes, premiums, implied vols, Greeks.
- **Typical uses:** Volatility surface, FX derivatives pricing.

### 3.3 FX Futures

- **CME:** Currency futures (EUR/USD, JPY/USD, etc.).
- **ICE:** FX futures.
- **Coverage:** G10, EM.
- **Frequency:** Tick, daily.
- **Content:** Prices, volumes, open interest.

### 3.4 Cross-Currency Basis

- **Sources:** Bloomberg, Refinitiv, broker quotes.
- **Coverage:** USD/EUR, USD/JPY, USD/GBP basis swaps.
- **Frequency:** Daily.
- **Content:** Basis spreads, implied dollar funding costs.
- **Typical uses:** XVA, funding, collateral modeling.

---

## 4. Commodity Data

### 4.1 Energy

- **Sources:** CME, ICE, EIA, OPEC.
- **Coverage:** Crude oil (WTI, Brent), natural gas, refined products.
- **Frequency:** Real-time, daily, monthly.
- **Cost:** Free (EIA); commercial (CME, ICE).
- **Content:** Spot, futures, options, inventories, production.
- **Typical uses:** Commodity pricing, energy derivatives, macro analysis.

### 4.2 Metals

- **Sources:** CME, LME, COMEX, Shanghai Futures Exchange.
- **Coverage:** Gold, silver, copper, aluminum, platinum.
- **Frequency:** Real-time, daily.
- **Content:** Prices, inventories, warehouse stocks.
- **Typical uses:** Safe-haven analysis, industrial demand, inflation hedge.

### 4.3 Agriculture

- **Sources:** CME, CBOT, ICE, USDA.
- **Coverage:** Corn, wheat, soybeans, cotton, coffee, sugar.
- **Frequency:** Real-time, daily, monthly.
- **Content:** Prices, production, exports, weather.
- **Typical uses:** Food inflation, commodity trading, supply chain.

### 4.4 Carbon and ESG Commodities

- **Sources:** ICE, EEX, CME.
- **Coverage:** EU ETS, California Cap-and-Trade, RGGI.
- **Frequency:** Daily.
- **Content:** Carbon prices, allowances, offsets.
- **Typical uses:** Climate risk, ESG investing, compliance.

---

## 5. Macro and Official Statistics

### 5.1 FRED (Federal Reserve Economic Data)

- **Coverage:** US and global macro indicators.
- **Frequency:** Daily, weekly, monthly, quarterly, annual.
- **Content:** Interest rates, inflation, employment, GDP, money supply, financial stress.
- **Cost:** Free.
- **Access:** API, pandas_datareader, web.
- **Strengths:** Free; comprehensive; well-documented.

### 5.2 BIS (Bank for International Settlements)

- **Coverage:** Global FX, interest rates, credit, property prices.
- **Frequency:** Monthly, quarterly, annual.
- **Content:** Policy rates, exchange rates, credit-to-GDP gaps, debt service ratios.
- **Cost:** Free.
- **Access:** SDMX API, web.
- **Strengths:** Free; authoritative; long history.

### 5.3 IMF IFS (International Financial Statistics)

- **Coverage:** Global macro indicators.
- **Frequency:** Monthly, quarterly, annual.
- **Content:** GDP, inflation, exchange rates, interest rates, trade, government finance.
- **Cost:** Free.
- **Access:** API, bulk download.
- **Strengths:** Free; comprehensive global coverage.

### 5.4 World Bank

- **Coverage:** Global development indicators.
- **Frequency:** Annual.
- **Content:** GDP, poverty, education, health, governance.
- **Cost:** Free.
- **Access:** API, bulk download.

### 5.5 OECD

- **Coverage:** Developed economies macro indicators.
- **Frequency:** Monthly, quarterly, annual.
- **Content:** GDP, inflation, employment, trade, confidence.
- **Cost:** Free (some restricted).
- **Access:** API, SDMX.

### 5.6 Central Bank Data

- **Federal Reserve:** H.15 rates, H.4.1 balance sheet, FOMC minutes.
- **ECB:** Yield curves, monetary policy, bank lending survey.
- **Bank of England:** Yield curves, money markets, financial stability.
- **BOJ:** Yield curves, monetary policy, Tankan survey.
- **PBOC:** Policy rates, money supply, credit data.
- **Cost:** Free.
- **Access:** Central bank websites, APIs.

---

## 6. Market-Implied Data

### 6.1 Inflation Expectations

- **Sources:** TIPS breakeven inflation, inflation swaps, surveys (University of Michigan, NY Fed).
- **Coverage:** US, UK, Eurozone.
- **Frequency:** Daily, monthly.
- **Content:** Breakeven inflation rates, inflation swap rates, survey expectations.
- **Typical uses:** Inflation forecasting, TIPS pricing, macro analysis.

### 6.2 Growth Expectations

- **Sources:** Equity risk premium, credit spreads, GDP nowcasts.
- **Coverage:** US, global.
- **Frequency:** Daily, monthly.
- **Content:** Implied growth rates, recession probabilities.
- **Typical uses:** Regime identification, asset allocation.

### 6.3 Volatility Indices

- **VIX (CBOE):** S&P 500 implied volatility.
- **MOVE (ICE):** Treasury volatility.
- **OVX (CBOE):** Oil volatility.
- **GVZ (CBOE):** Gold volatility.
- **Cost:** Free (delayed) or commercial (real-time).
- **Access:** CBOE, ICE, Bloomberg.
- **Typical uses:** Risk management, regime identification, volatility forecasting.

---

## 7. Data Quality and Adjustments

### 7.1 Yield Curve Construction

- **Bootstrapping:** Solve for zero rates from coupon-bearing bonds.
- **Spline fitting:** Smooth yield curve (Nelson–Siegel, Svensson).
- **Multi-curve:** OIS discounting + projection curves post-2008.

### 7.2 FX Fixings

- **WM/Reuters 4pm fix:** Benchmark for daily FX.
- **ECB reference rates:** Daily euro reference rates.
- **BIS effective exchange rates:** Trade-weighted indices.

### 7.3 Commodity Curves

- **Backwardation/contango:** Term structure shape.
- **Roll yield:** Return from rolling futures.
- **Convenience yield:** Benefit of holding physical.

### 7.4 Macro Revisions

- **Problem:** GDP, employment data revised; historical data changes.
- **Solution:** Use real-time vintages (ALFRED); track revisions.

---

## 8. Implementation Notes

- **Python:** `pandas_datareader` (FRED, OECD), `wbgapi` (World Bank), `sdmx` (BIS, IMF), `pandasdmx`.
- **Storage:** Parquet for time series; DuckDB for analytics; TimescaleDB for tick data.
- **Validation:** Cross-check with multiple sources; verify seasonal adjustments; check for revisions.
- **Performance:** Use `polars` for large datasets; vectorize operations; cache frequently accessed data.
