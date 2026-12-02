---
title: "ESG, Private Markets & Real Estate Data"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/33_FINANCIAL_DATASETS/10_ESG_PRIVATE_MARKETS_REAL_ESTATE_DATA.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (first pass)"
scope: "Three specialized data categories: ESG ratings and controversy data, private-market benchmarks and fund data, and real-estate indices/transaction data."
---
# ESG, Private Markets & Real Estate Data

**Status:** Deep (first pass)
**Scope:** Three specialized data categories: ESG ratings and controversy data, private-market benchmarks and fund data, and real-estate indices/transaction data.

These categories share a common trait: the data is sparse, self-reported, and structurally biased toward survivors and large players. Understanding each category's coverage limits is essential before building models on them.

---

## 1. ESG Data

### 1.1 Rating Agencies

| Provider | Methodology | Coverage |
|----------|-------------|----------|
| MSCI ESG Ratings | Best-in-class peer comparison; AAA–CCC letter grades | ~8,500 companies, global |
| Sustainalytics (Morningstar) | Absolute ESG risk scoring; lower = better | ~15,000 companies |
| ISS ESG (Institutional Shareholder Services) | Governance-focused + ESG scores | ~7,000+ companies |
| Bloomberg ESG | Data-driven scores + raw metrics | ~11,000 companies |
| S&P Global ESG Scores | Similar to MSCI approach | ~5,000+ companies |
| FTSE Russell ESG | Governance-heavy scoring | Global indices |
| Refinitiv/LSEG ESG | Data breadth | ~9,000+ companies |

### 1.2 The ESG Rating Divergence Problem

ESG ratings are notoriously inconsistent: Berg, Koelbel & Rigobon (2022, *Review of Finance*) found average pairwise correlation among six major raters of only ~0.54 — compared to ~0.99 for credit ratings. The divergence stems from:

- **Different scopes**: some rate "ESG risk to the firm" (Sustainalytics), others "ESG performance of the firm" (MSCI, ISS).
- **Weighting differences**: sector materiality matrices differ — what matters for a bank differs from a miner.
- **Data sources**: each rater uses proprietary sources plus company self-reporting.

**Implication**: do not treat ESG scores as ground truth. Research designs should either use a specific rater consistently (and disclose which) or use raw ESG metrics (emissions, board diversity, controversies) directly.

### 1.3 Controversy & Event Data

| Source | Content |
|--------|---------|
| RepRisk | ESG controversy incidents, severity scores |
| Sustainalytics controversies | Controversy categories and levels |
| ISS ESG controversies | Event-level flags |
| GDELT/news text | Free alternative — search for ESG keywords |
| CDP (Carbon Disclosure Project) | Company-reported environmental data |
| Transition Pathway Initiative | Company climate-transition plans |

### 1.4 Quant Uses

- **ESG factor**: long high-rated/short low-rated — returns have been weak post-2021 (ESG alpha decay).
- **Controversy events**: event-study abnormal returns after RepRisk-flagged incidents.
- **Climate risk**: physical-risk scoring (Moody's RMS, Jupiter), transition-risk metrics (financed emissions via PCAF).
- **Stewardship/engagement**: ISS/Glass Lewis voting recommendations — useful for governance signals.

---

## 2. Private Markets Data

### 2.1 The Coverage Problem

Private markets (PE, VC, private credit, real assets) lack public prices and mandatory disclosure. All data is either (a) self-reported by fund managers to benchmark providers, or (b) estimated from sparse transactions. This creates severe survivorship and self-reporting biases.

### 2.2 Benchmark & Index Providers

| Provider | Coverage | Content |
|----------|----------|---------|
| Cambridge Associates | PE, VC, real estate, natural resources | Quarterly index returns since 1986, public-market equivalents (PME) |
| Burgiss (now part of MSCI) | Private credit, real estate, PE | NAV-based valuations, lender data |
| Preqin | PE, VC, real estate, infrastructure, private debt | Fund-level cash flows, deals, GP/LP profiles — the broadest coverage |
| PitchBook (Morningstar) | PE, VC, M&A, IPOs | Deal-level data, valuations, cap tables |
| MSCI Private Assets | PE, private credit, real estate, infrastructure | Index + analytics |
| S&P Global Private Markets | Leveraged loans, direct lending | Bank-reference data |
| StepStone Group | Private markets indices | Quarterly returns |
| CAIA (Chartered Alternative Investment Analyst) | Private markets education/data | Certification-level content |

### 2.3 Key Methodological Issues

1. **Appraisal smoothing**: private-asset valuations are quarterly and based on appraisals/models, not market trades — reported volatility is artificially low (Getmansky, Lo & Makarov 2004 "smoothing" literature).
2. **Survivorship bias**: fund databases capture only funds that report to the provider; failed funds that never reported are missing.
3. **Self-selection**: GPs report to Preqin/PitchBook strategically — top performers over-report.
4. **Stale pricing**: quarterly NAVs lag public markets by weeks to months — creates artificial diversification benefits in 60/40-type analyses.
5. **Denominator effects**: fund-size growth mechanically inflates reported AUM without any signal.

### 2.4 Academic Workarounds

- Use **public-market equivalents (PME)** (Kaplan–Schoar) to compare private funds against public indices on cash-flow timing.
- Use **Burgiss lender data** or **S&P LCD** for private credit — more frequent and transaction-based than fund NAVs.
- For VC: PitchBook deal-level data is richer than fund-level but still incomplete for failed startups.

Canonical references: Getmansky, Lo & Makarov (2004, *Journal of Financial Economics*) on appraisal smoothing; Harris, Jenkinson & Kaplan (2014) on PE returns; Phalippou (2020) on VC data quality.

---

## 3. Real Estate Data

### 3.1 House Price Indices

| Index | Coverage | Methodology |
|-------|----------|-------------|
| Case-Shiller (S&P CoreLogic) | US metro areas | Repeat-sales regression — canonical house-price index since 1987 |
| FHFA HPI | US | Purchase-only + refi-based indices |
| Zillow Home Value Index (ZHVI) | US metros, ZIPs | Automated-valuation-model-based — daily updates, model risk |
| CoreLogic / Black Knight | US | Multiple index families |
| Halifax / Nationwide (UK) | UK | Monthly house price indices |
| Eurostat HPI | EU | Owner-occupied + rental components |
| BIS residential property prices | Global | Long historical series by country |

### 3.2 Commercial Real Estate

| Source | Content |
|--------|---------|
| RCA (now part of MSCI/Green Street) | US commercial property transactions — the canonical CRE dataset |
| Green Street | CRE pricing, cap rates, index data |
| CBRE / JLL / Cushman & Wakefield | Broker research, vacancy/absorption stats |
| CoStar | Property-level listings, transactions, tenant data |
| NCREIF Property Index | Institutional-quality US CRE appraisal-based returns |
| NAREIT | REIT indices — public-market real estate |
| MSCI IPD / GRESB | Global property indices + ESG benchmarks |

### 3.3 Real Estate Investment Trusts (REITs)

NAREIT and FTSE EPRA provide REIT indices by sector (equity, mortgage, healthcare, industrial, retail, office, residential, diversified). REITs are the liquid expression of real estate — useful for factor models including a "real estate factor" (e.g., in international factor models).

### 3.4 Key Issues

- **Appraisal lag**: NCREIF and RCA indices are appraisal/transaction-based and smooth — same smoothing problem as private equity.
- **Geographic granularity**: Case-Shiller is metro-level; ZIP-level data (Zillow) is model-generated and noisier.
- **Commercial vs. residential**: completely different dynamics — CRE is income-producing with cap rates; residential is consumption + investment hybrid.
- **Transaction vs. index**: RCA transaction data is point-in-time but sparse in small markets; index data is smooth but backward-looking.

---

## 4. ESG Metrics Taxonomy

### 4.1 The Three Pillars

| Pillar | Example Metrics | Data Sources |
|--------|-----------------|--------------|
| Environmental (E) | GHG emissions (Scope 1/2/3), energy use, water, waste, renewable energy %, TCFD alignment | CDP, company reports, Sustainalytics, Bloomberg |
| Social (S) | Employee diversity, labor practices, community impact, human rights, product safety | Company reports, ISS, Sustainalytics |
| Governance (G) | Board independence, executive pay, shareholder rights, anti-corruption, board diversity | ISS, MSCI, Glass Lewis, company filings |

### 4.2 Raw Metrics vs. Scores

Raw metrics (e.g., "Scope 1 emissions intensity", "board independence %") are more comparable across raters than composite scores. Scores are useful for screening but should be accompanied by raw metrics for research.

### 4.3 Sector Materiality

Different ESG issues matter for different sectors:

| Sector | Key ESG Issues |
|--------|----------------|
| Energy/Oil & Gas | GHG emissions, reserves, transition risk, spills |
| Financials | Climate risk in lending, governance, financial inclusion |
| Technology | Data privacy, labor practices, e-waste |
| Healthcare | Drug access, clinical trials, patient safety |
| Mining | Tailings, community relations, water use |
| Retail | Supply chain labor, product safety, packaging |

MSCI and Sustainalytics use sector-specific materiality matrices — a "high ESG score" for a bank means different things than for a miner.

## 5. Private Credit Deep Dive

Private credit (direct lending, mezzanine, distressed) has grown to ~$1.7T AUM. Key datasets:

| Source | Content |
|--------|---------|
| S&P LCD (PitchBook) | Leveraged loan pricing, spreads, covenant data |
| Burgiss | Private credit fund NAVs, lender-level data |
| Preqin | Private credit fund cash flows, deals |
| KBRA/D&B | Leveraged loan indices, default data |
| Morningstar LSTA | Leveraged loan index returns |

### 5.1 Why Private Credit Data Is Better Than PE

Private credit has more frequent valuations (quarterly vs. annual for PE), more standardized covenants, and more transaction-based pricing (leveraged loans trade). The S&P/LSTA leveraged loan index is a usable return series.

### 5.2 Direct Lending Specifics

Direct lending (non-bank lenders making senior secured loans to mid-market companies) grew post-2008 as banks retreated. Data is sparse — most loans are held to maturity. Academic proxies include BDC (business development company) NAVs, which are public.

## 6. Real Estate Transaction & Index Detail

### 6.1 Case-Shiller Methodology

The Case-Shiller index uses a **repeat-sales regression**: for each property sold twice, the price change between sales is regressed on time dummies. This controls for property heterogeneity without needing property characteristics. The index is value-weighted by transaction value.

### 6.2 RCA Transaction Data

RCA (Real Capital Analytics, now MSCI/Green Street) provides property-level transaction records: sale price, cap rate, NOI, property type, location, buyer/seller type. Coverage: institutional-quality US commercial properties since 1969. Key for cap-rate and price discovery research.

### 6.3 NCREIF Appraisal Smoothing

NCREIF Property Index is appraisal-based (quarterly). Appraisals lag market values, creating artificially smooth returns. The Geltner (1991) unsmoothing method estimates the unsmoothed return:

$$R_t^{unsmoothed} = \frac{R_t^{observed} - \alpha \bar{R}}{1 - \alpha}$$

where $\alpha$ is the smoothing parameter estimated from the autocorrelation of observed returns.

### 6.4 REIT Factor Construction

REIT indices (NAREIT, FTSE EPRA) provide sector-level returns. REITs are the liquid expression of real estate — useful for factor models including a "real estate factor." The Fama-French momentum and value factors can be extended to include REITs.

## 7. Cross-Cutting Issues

| Issue | ESG | Private Markets | Real Estate |
|-------|-----|-----------------|-------------|
| Self-reporting bias | High (company disclosures) | Very high (GP reports) | Medium (appraisals) |
| Survivorship | Medium | Very high | Low |
| Smoothing/staleness | Low | Very high | High (appraisal) |
| Coverage gaps | Emerging markets, SMEs | Failed funds, small GPs | Small markets, non-institutional CRE |
| Revision | Ratings change frequently | NAVs rarely restated | Indices revised on re-basing |

Canonical references: Berg, Koelbel & Rigobon (2022); Getmansky, Lo & Makarov (2004); Case & Shiller (1989, original repeat-sales paper); Geltner & Miller (1991) on appraisal smoothing.
