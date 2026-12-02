---
title: "30.25 Systematic Macro Strategies, CTA Programs, and Global Macro Trading"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/25_SYSTEMATIC_MACRO_STRATEGIES_CTA_GLOBAL_MACRO.md
document_type: document
last_reviewed: 2026-11-30
---
# 30.25 Systematic Macro Strategies, CTA Programs, and Global Macro Trading

## 1. Introduction

This file covers systematic approaches to macro trading: (i) **systematic macro strategies** — rules-based trading of macro themes; (ii) **CTA programs** — commodity trading advisor trend-following; and (iii) **global macro** — discretionary and systematic trading of currency, rates, and equity markets. Canonical references: AQR (2013) *A Century of Evidence on Trend-Following*; Hurst, Ooi, Pedersen (2017) *A Century of Evidence on Trend-Following Investing*; BIS papers on macro trading.

## 2. Systematic Macro Strategies

### 2.1 Strategy types

| Strategy | Signal | Instruments |
|---|---|---|
| Trend following | Price momentum | Futures, ETFs |
| Carry | Interest rate differentials | FX, bonds |
| Value | PPP, long-term fair value | FX, equities |
| Defensive | Low volatility, quality | Equities, bonds |
| Macro themes | Central bank policy, geopolitics | Multi-asset |

### 2.2 Systematic vs. discretionary

| Factor | Systematic | Discretionary |
|---|---|---|
| Decision-making | Rules-based, backtested | Judgment, experience |
| Scalability | High (rules apply broadly) | Low (limited by attention) |
| Consistency | High (no emotion) | Variable (biases) |
| Adaptability | Low (rules fixed) | High (can change approach) |
| Capacity | High (can scale) | Low (limited by liquidity) |

### 2.3 Implementation

- **Signal generation**: compute signals across instruments.
- **Signal combination**: combine signals into portfolio weights.
- **Risk management**: position sizing, volatility targeting, drawdown limits.
- **Execution**: trade implementation, transaction cost management.

## 3. CTA Programs

### 3.1 Trend following

CTAs (Commodity Trading Advisors) primarily use **trend following**:

- **Time-series momentum**: go long if past returns positive, short if negative.
- **Lookback periods**: 1 month to 12 months (longer = slower).
- **Volatility scaling**: position size ∝ 1/volatility.

**Worked example 3.1.** Trend signal: 6-month return > 0 → long. Crude oil 6-month return = +15% → long $10M notional. If oil rises another 10%, profit = $1M. If oil falls 10%, loss = $1M. Win rate ~40%, avg win/loss ratio ~1.5:1 → positive expectancy.

### 3.2 CTA performance

- **Long-term returns**: ~8–10% annualized (1970–2020).
- **Correlation**: low to equities (~0.1–0.2), negative in crises.
- **Crisis alpha**: CTAs perform well in equity bear markets (2008, 2020).

### 3.3 CTA decay

- **Crowding**: more capital → lower returns.
- **Regime change**: markets become more mean-reverting → trend signals fail.
- **Capacity constraints**: large AUM → market impact.

## 4. Global Macro Trading

### 4.1 Discretionary macro

Global macro funds trade macro themes:

- **Currency trades**: central bank divergence, carry trades.
- **Rates trades**: yield curve trades, inflation trades.
- **Equity trades**: country/sector allocation.
- **Commodity trades**: supply/demand imbalances.

### 4.2 Systematic macro

Rules-based macro:

- **Carry**: long high-yield currencies, short low-yield.
- **Value**: long undervalued currencies (PPP), short overvalued.
- **Momentum**: long recent winners, short recent losers.
- **Quality**: long stable economies, short fragile.

### 4.3 Risk management

- **Position sizing**: risk parity, volatility targeting.
- **Drawdown limits**: stop trading after X% loss.
- **Correlation limits**: limit exposure to correlated trades.
- **Tail risk hedging**: options on major indices.

**Worked example 4.1.** Global macro fund: $1B AUM, 20 positions, avg position $50M, avg vol 10%, target vol 8%. Position sizing: $50M × (8%/10%) = $40M effective exposure. If all positions lose 2σ (20%), portfolio loss = $1B × 20% × 8% = $160M = 16% drawdown — within limit.

## 5. Performance and Capacity

| Strategy | Annual return | Volatility | Sharpe | Capacity |
|---|---|---|---|---|
| Trend following | 8–12% | 10–15% | 0.6–0.8 | $10B+ |
| Carry | 5–8% | 8–12% | 0.5–0.7 | $5B+ |
| Value | 6–10% | 10–15% | 0.5–0.7 | $5B+ |
| Global macro | 10–15% | 15–25% | 0.5–0.8 | $1B+ |

## 6. Canonical References

- Hurst, B., Ooi, Y., Pedersen, L. (2017). *A Century of Evidence on Trend-Following Investing*, JPM.
- AQR (2013). *A Century of Evidence on Trend-Following*.
- BIS (2023). *The commodity markets* — CTA section.
- Gray, S., Vogel, J. (2016). *Analyzing volatility of CTAs*, Journal of Alternative Investments.
- IMF (2023). *Global Financial Stability Report* — hedge fund section.
- Société Générale CTA index methodology.

## 7. Exercises

1. Design a systematic trend-following strategy: specify lookback, signal, position sizing, and risk limits. Backtest on 10 years of futures data.
2. Compare CTA performance in: (a) 2008 crisis, (b) 2020 COVID crash, (c) 2022 bond bear market. What explains differences?
3. For a global macro fund with $500M AUM, allocate across: FX carry, rates value, equity momentum, commodity trend. Specify weights and risk limits.
4. Analyze CTA crowding: if CTA AUM doubles, estimate impact on trend-following returns. What are the limits?
