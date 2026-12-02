---
title: "22.19 Carbon Markets Deep Dive, Metals Markets, and Commodity Index Construction"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/19_CARBON_MARKETS_METALS_COMMODITY_INDICES.md
document_type: document
last_reviewed: 2026-11-30
---
# 22.19 Carbon Markets Deep Dive, Metals Markets, and Commodity Index Construction

## 1. Introduction

This file covers three commodity areas not fully developed elsewhere: (i) **carbon markets** — EU ETS, voluntary carbon markets, and carbon derivatives; (ii) **metals markets** — base metals, precious metals, and the London Metal Exchange structure; and (iii) **commodity index construction** — how indices like S&P GSCI, Bloomberg Commodity are built and their investment implications. Canonical references: EU ETS directives; LME contract specifications; Gorton & Rouwenhorst (2006) *Facts and Fantasies about Commodity Futures*.

## 2. Carbon Markets

### 2.1 EU Emissions Trading System (EU ETS)

The world's largest carbon market:

- **Coverage**: ~40% of EU emissions (power, industry, aviation).
- **Cap**: total emissions cap declines ~4.3%/year to 2030.
- **Allowances**: EUAs (EU Allowances) traded on ICE/EEX.
- **Price**: €80–100/ton (2023–2024), up from €20–30 (2020–2021).

### 2.2 Carbon price dynamics

Carbon prices respond to:

- **Policy**: MSR (Market Stability Reserve) withdrawals/injections.
- **Energy prices**: gas vs. coal switching → allowance demand.
- **Economic activity**: industrial output → emissions → demand.
- **Speculation**: financial participants ~20–30% of market.

**Worked example 2.1.** Gas price falls from €100/MWh to €50/MWh → gas becomes cheaper than coal → power generators switch to gas → fewer emissions → EUA demand falls → carbon price declines ~20%. Conversely, gas price spike → coal switching → EUA demand rises → price up.

### 2.3 Carbon derivatives

| Derivative | Underlying | Use |
|---|---|---|
| EUA futures | Dec-1 delivery | Hedging, speculation |
| EUA options | Futures prices | Price protection |
| EUA spreads | Dec-1 vs. Dec-2 | Term structure trading |
| CER/ERU | Offset credits | Compliance flexibility |

### 2.4 Voluntary carbon markets (VCM)

VCM trades carbon offsets for voluntary corporate commitments:

- **Credits**: REDD+ (forests), cookstoves, renewable energy, direct air capture.
- **Price**: $5–50/ton depending on project quality/vintage.
- **Issues**: additionality, permanence, double-counting, verification.

VCM is ~1% of EU ETS size but growing rapidly. Quality concerns led to calls for regulation (ICVCM core carbon principles).


## 3. Metals Markets

### 3.1 LME structure

London Metal Exchange trades base metals:

| Metal | Contract size | Use |
|---|---|---|
| Copper | 25 tonnes | Construction, electronics |
| Aluminum | 25 tonnes | Packaging, transport |
| Zinc | 25 tonnes | Galvanizing, brass |
| Nickel | 6 tonnes | Stainless steel, batteries |
| Lead | 25 tonnes | Batteries, construction |
| Tin | 5 tonnes | Solder, electronics |

### 3.2 LME warehousing and spreads

LME metals trade with **warehouse warrants** — receipts for metal stored in LME-approved warehouses. Cash-3M spread reflects:

- **Backwardation** (cash > 3M): tight supply, high demand.
- **Contango** (cash < 3M): surplus, storage costs.

**Worked example 3.1.** Copper cash-3M spread = +$50/ton (backwardation). Spot buyer pays premium for immediate delivery vs. 3-month forward. Arbitrageurs buy 3M futures, sell cash → earn $50/ton minus storage/financing.

### 3.3 Precious metals

| Metal | Price driver | Investment use |
|---|---|---|
| Gold | Safe haven, inflation hedge, central bank demand | ETF, reserves |
| Silver | Industrial + monetary | ETF, solar panels |
| Platinum | Automotive catalysts | Industrial + investment |
| Palladium | Automotive catalysts | Industrial (Russia supply risk) |

Gold has unique properties: no yield, low correlation to equities, central bank buying (~1000 tons/year). Gold price ≈ $2000–2500/oz (2024).

## 4. Commodity Index Construction

### 4.1 S&P GSCI

S&P Goldman Sachs Commodity Index:

- **24 commodities** across energy (67%), metals (8%), agriculture (25%).
- **Production-weighted**: weights by global production, not market cap.
- **Roll yield**: futures-based, rolls monthly.

**Worked example 4.1.** Energy weight 67% → index dominated by oil/gas. In 2020 oil price collapse, GSCI fell ~40% despite agriculture stability — concentration risk.

### 4.2 Bloomberg Commodity Index (BCOM)

- **23 commodities**, more diversified than GSCI.
- **Equal-sector weighting**: energy 33%, metals 19%, agriculture 48% (roughly).
- **Liquidity-weighted**: weights by trading volume.

### 4.3 Index investment implications

| Index | Roll yield | Diversification | Tracking error |
|---|---|---|---|
| GSCI | Negative in contango | Low (energy-heavy) | High |
| BCOM | Less negative | Higher | Moderate |
| Equal-weight | Varies | Highest | High |

**Roll yield**: when futures curve is in contango (futures > spot), rolling futures loses money as contracts converge to spot. When in backwardation, roll yield positive. Energy markets often in contango → negative roll yield for GSCI.

### 4.4 Commodity factor investing
n
- **Momentum**: commodities exhibit time-series momentum.
- **Carry**: backwardation/contango predicts returns.
- **Value**: cheap vs. expensive commodities mean-revert.
- **Seasonality**: agricultural commodities have seasonal patterns.

## 5. Canonical References

- EU ETS directives; European Commission climate policy.
- LME contract specifications; LME warehousing reports.
- Gorton, G., Rouwenhorst, K. (2006). *Facts and Fantasies about Commodity Futures*, Financial Analysts Journal.
- Erb, C., Harvey, C. (2006). *The strategic and tactical value of commodity futures*, FAJ.
- ICVCM Core Carbon Principles (2023).
- S&P GSCI methodology; Bloomberg Commodity Index methodology.

## 6. Exercises

1. EUA futures: Dec-1 at €85, Dec-2 at €87. Compute calendar spread. If EUA spot is €83, which contract is rich/cheap?
2. Copper cash-3M spread +$80/ton. Arbitrage: buy 3M futures, sell cash. Compute profit if storage cost is $30/ton/month and financing is 5%.
3. GSCI vs. BCOM: energy weight 67% vs. 33%. If oil falls 30% and agriculture rises 10%, compute relative index performance.
4. VCM credit: REDD+ project sells 100k tons at $15/ton. If permanence risk is 20% (project reverses), expected value? How does this compare to EU ETS at €85?
