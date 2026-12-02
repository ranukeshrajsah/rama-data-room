---
title: "Macro & Statistical Datasets"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/09_MACRO_STATISTICAL_DATASETS.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Official statistical and macroeconomic datasets: ALFRED vintage data, FRED, OECD, UN Comtrade, WTO, IMF, BIS, national central banks, and academic replication archives."
---
# Macro & Statistical Datasets

**Status:** Deep (first pass)
**Scope:** Official statistical and macroeconomic datasets: ALFRED vintage data, FRED, OECD, UN Comtrade, WTO, IMF, BIS, national central banks, and academic replication archives.

Macro datasets underpin factor models, regime-switching models, monetary-policy research, and international finance. Unlike market data, macro data arrives with revisions, publication lags, and definitional changes — point-in-time correctness is essential for backtests.

---

## 1. FRED & ALFRED (Federal Reserve Bank of St. Louis)

### 1.1 FRED

FRED (Federal Reserve Economic Data) hosts ~800k time series from 100+ sources: US and international macro, financial market series (yields, spreads, indices), and regional data. Free API, daily updates.

Key series for quant research:

| Series | Content |
|--------|---------|
| `DGS10`, `DGS2`, `DGS30` | Treasury constant-maturity yields |
| `T10Y2Y` | 10y–2y spread — recession indicator |
| `BAMLH0A0HYM2` | ICE BofA US High Yield OAS |
| `VIXCLS` | CBOE VIX |
| `DEXUSEU`, `DEXJPUS` | USD/EUR, USD/JPY spot |
| `UNRATE`, `CPIAUCSL`, `PAYEMS` | US labor/inflation |
| `WALCL` | Fed balance sheet |
| `SOFR` | Secured overnight financing rate |

### 1.2 ALFRED — Vintage Data

ALFRED (Archival FRED) preserves **every vintage** of each series — the value as it was known on each historical date. This solves the look-ahead problem in macro backtesting.

The problem: US GDP for Q1 is first estimated ~April 25, then revised through three annual comprehensive revisions over 5 years. A backtest using "final" GDP values for 1990 is using information unavailable until ~1995. ALFRED lets you query "what did the market know about Q1-1990 GDP on June 1, 1990?"

```text
ALFRED endpoint: fred/series/vintagedates + fred/series/observations
  ?series_id=GDPC1&realtime_start=1990-06-01&realtime_end=1990-06-01
```

ALFRED coverage includes major US series (GDP, CPI, employment, industrial production, yields, spreads) — not all FRED series have vintages. The ALFRED "vintage dates" endpoint lists all release dates for a series.

### 1.3 Practical Use

For point-in-time macro features: pull each observation with its `realtime_start`/`realtime_end` vintage date, then merge with market data on the vintage date (not the observation date). This is the correct treatment for nowcasting and regime models.

---

## 2. International & Multilateral Sources

### 2.1 BIS (Bank for International Settlements)

| Dataset | Content |
|---------|---------|
| BIS Data Portal | Credit to non-financial sector, property prices, exchange rates, policy rates, debt securities statistics |
| Locational/consolidated banking stats | Cross-border bank claims — financial-stability research |
| Triennial FX survey | Global FX turnover by venue/currency pair — every 3 years |
| Effective exchange rate indices | Broad/narrow trade-weighted indices |

Free SDMX API. The BIS credit gap (credit-to-GDP gap) is a standard early-warning indicator used by the BIS itself and central banks.

### 2.2 IMF

| Dataset | Content |
|---------|---------|
| IFS (International Financial Statistics) | ~200 countries, monthly/annual macro |
| BOP/IIP | Balance of payments, international investment position |
| WEO (World Economic Outlook) | Growth/inflation forecasts with vintages |
| Direction of Trade | Bilateral trade |
| Financial Access Survey | Banking/financial inclusion |

IMF data lag ~2 months; the WEO forecast vintages are useful for nowcast-benchmark studies.

### 2.3 World Bank & UN

| Source | Content |
|--------|---------|
| World Bank WDI | ~1,400 indicators, 217 economies — development, poverty, education |
| UN Comtrade | Merchandise trade flows by HS code — the canonical trade dataset |
| UNCTADstat | FDI, maritime trade, development |
| UN Data | Aggregates across UN agencies |

---

## 3. Trade & Tariff Data

### 3.1 UN Comtrade

UN Comtrade is the world's largest trade database: merchandise imports/exports by reporter, partner, commodity (HS 6-digit), and period. Free API with rate limits; paid subscriptions for bulk. Coverage back to 1962 for many reporters.

**Quant uses**: terms-of-trade analysis, tariff-shock event studies, supply-chain exposure mapping (which countries supply which inputs to which industries), trade-policy uncertainty indices (e.g., Caldara–Iacoviello using newspaper text).

### 3.2 WTO

WTO data: bound tariffs, applied tariffs (via Integrated Database / Tariff Download Facility), trade policy reviews, dispute settlements. Useful for trade-restriction event studies — e.g., Section 301 tariff announcements mapped to affected HS codes and firm-level exposure.

### 3.3 National Customs

US Census (USA Trade Online), Eurostat COMEXT, China Customs — granular firm-level trade data for larger economies.

---

## 4. Central Bank & National Sources

| Source | Content |
|--------|---------|
| Federal Reserve (FRED/ALFRED, H.15, G.19, Z.1) | US rates, credit, flow of funds |
| ECB Statistical Data Warehouse | Euro area macro, yields, credit |
| BoJ / BoE / BoC / RBA / PBoC | National macro, policy rates, balance sheets |
| OECD | National accounts, productivity, PMIs, leading indicators, economic outlook vintages |
| BEA / BLS | US national accounts, CPI/PPI, employment — primary sources behind FRED series |
| Eurostat | EU harmonized indices, structural business stats |
| Statistics Canada, ABS (Australia), Destatis (Germany) | National statistical offices |

OECD's Economic Outlook provides forecast vintages; its STAN/ANBERD databases cover national accounts and industrial production by sector — useful for sector-level nowcasting models.

---

## 5. Market-Implied & High-Frequency Macro

| Source | Content |
|--------|---------|
| FRED daily series | Fed funds futures-implied rates, breakevens, TIPS |
| Cleveland Fed inflation nowcasting | Daily nowcast of CPI/PCE — a model output, not raw data, but widely used as benchmark |
| Atlanta Fed GDPNow | Quarterly GDP nowcast — same caveat |
| NY Fed DSGE / staff nowcasts | Model-based nowcasts |
| Bloomberg/Refinitiv surveys | Professional forecaster consensus (consensus economics) |

These are *derived* series, not primary data — useful as features or benchmarks but carry model risk.

---

## 6. Academic Replication & Curated Archives

| Source | Content |
|--------|---------|
| AQR Data Library | Factor returns, betting-against-beta, quality-minus-junk — free |
| Ken French Data Library | Fama–French factors, industry portfolios, momentum — free, the standard |
| Global Factor Data (Jensen, Kelly, Pedersen) | Global factor library |
| WRDS `macro`/`fred` mirrors | Bulk downloads |
| replication archives | Journal-of-Finance-style replication files (often on authors' sites or AEA Data Editor) |
| Goyal–Welch "Predictive Regression" data | The canonical equity-premium-prediction dataset |

---

## 7. Nowcasting & High-Frequency Macro

### 7.1 Nowcasting Methodology

Nowcasting estimates current-quarter/period macro variables before official release. Standard approaches:

| Method | Description | Example |
|--------|-------------|---------|
| Bridge equations | Monthly indicators → quarterly GDP | Industrial production, retail sales → GDP |
| Factor models | Extract common factor from many series | McCracken–Ng FRED-MD |
| Mixed-frequency | MIDAS/DFM for mixed daily/monthly | GDPNow-style daily updates |
| Text/news | NLP on news flow | GDPNow incorporates some text |

### 7.2 Key Nowcast Targets

| Variable | Frequency | Nowcast Horizon | Key Indicators |
|----------|-----------|-----------------|----------------|
| US GDP | Quarterly | ~1 month before advance | Industrial production, retail sales, trade, inventories |
| CPI/PCE inflation | Monthly | ~2 weeks before release | Gas prices, used-car prices, rent data, food prices |
| Nonfarm payrolls | Monthly | ~1 week before release | Initial claims, ADP, JOLTS, ISM employment |
| PMI | Monthly | Flash estimate | ISM/PMI surveys, hard data |

### 7.3 High-Frequency Data Sources

| Source | Content | Frequency |
|--------|---------|-----------|
| Credit card panels | Consumer spending | Daily/weekly |
| Rail freight (AAR) | US freight volumes | Weekly |
| TSA checkpoint numbers | Travel demand | Daily |
| OpenTable/Resy | Restaurant reservations | Daily |
| Mobility data (Google/Apple) | Movement patterns | Daily |
| Energy (EIA, Baker Hughes) | Oil/gas production | Weekly |
| Freightos Baltic Index | Shipping rates | Daily |

These high-frequency indicators are increasingly used in professional nowcasting alongside traditional macro data.

## 8. Yield Curve Construction

Risk-free yield curves are foundational for derivatives pricing and macro modeling. Sources:

| Source | Methodology | Coverage |
|--------|-------------|----------|
| FRED treasury yields | Constant maturity from market yields | US nominal Treasuries |
| Fed Gürkaynak-Sack-Wright | Spline-fitted instantaneous forward curve | US, daily since 1961 |
| ECB yield curves | Svensson model | Euro area |
| BIS | Long-term yields by country | Global |
| OptionMetrics | Zero-coupon yield curve for options | US |

The Gürkaynak-Sack-Wright (2007) model fits a flexible spline to Treasury yields, producing smooth instantaneous forward rates — the standard for US academic research. For other countries, central banks publish their own curve construction methodologies.

## 9. National Accounts Structure

Understanding GDP accounting helps interpret macro data:

| Component | Formula | Weight (US) |
|-----------|---------|-------------|
| Consumption (C) | Personal consumption expenditures | ~68% |
| Investment (I) | Business fixed investment + residential + inventories | ~18% |
| Government (G) | Federal + state + local | ~17% |
| Net Exports (NX) | Exports − imports | ~−3% |

GDP = C + I + G + NX (expenditure approach). The income approach (wages + profits + taxes + depreciation) should equal the expenditure approach — discrepancies are the "statistical discrepancy."

### 9.1 Key National Accounts Series

| Series | Frequency | Content |
|--------|-----------|---------|
| GDP | Quarterly | Total output |
| Personal income | Monthly | Wages, transfers, dividends |
| PCE price index | Monthly | Fed's preferred inflation measure |
| CPI | Monthly | BLS inflation measure |
| PPI | Monthly | Producer prices |
| Employment cost index | Quarterly | Labor cost growth |
| Productivity | Quarterly | Output per hour |

## 10. Data Quality Issues Specific to Macro

1. **Revision bias**: most macro series are revised; using final values inflates backtest performance. Always prefer ALFRED vintages for any series with meaningful revision.
2. **Publication lags & calendars**: release dates are irregular (e.g., employment report first Friday, CPI mid-month); build an event calendar and join on release timestamp, not period end.
3. **Geographic aggregation changes**: EU membership changes, country reclassifications (e.g., "advanced" vs. "emerging" reclassifications by index providers).
4. **Definitional breaks**: CPI methodology changes (e.g., owners' equivalent rent), GDP benchmark revisions — version the data.
5. **Survey vs. administrative**: survey-based series (ISM, confidence) are noisier and revise more than administrative ones (payrolls, industrial production).
6. **Seasonal adjustment**: SA vs. NSA series measure different things; never mix. Revisions to seasonal factors create additional vintage complexity.

## 11. Data Licensing & Access Notes

| Source | License | API | Bulk Download |
|--------|---------|-----|---------------|
| FRED/ALFRED | Free (St. Louis Fed) | REST API | CSV bulk |
| BIS | Free | SDMX API | CSV/SDMX |
| IMF | Free | SDMX API | Bulk download |
| World Bank | Free | REST API | CSV bulk |
| UN Comtrade | Free tier + paid | REST API | Subscription |
| OECD | Free | SDMX API | CSV bulk |
| WTO | Free tier + paid | API | Bulk download |
| Eurostat | Free | SDMX API | Bulk download |
| National central banks | Free | Varies | Varies |

### 11.1 Rate Limits & Bulk Access

- **FRED**: 120 requests/minute; bulk download for large pulls.
- **BIS**: SDMX API; no strict rate limit but bulk preferred.
- **IMF**: SDMX API; bulk download for full datasets.
- **Comtrade**: free tier limited to ~500 calls/day; paid for bulk.
- **OECD**: SDMX API; bulk download available.

For large-scale research, download bulk files rather than making individual API calls — it's faster and avoids rate limits.

Canonical references: Croushore & Stark (2001) on real-time data; ALFRED documentation (St. Louis Fed); McCracken & Ng (2016) on FRED-MD factor models; Goyal & Welch (2008) on return-predictability data.
