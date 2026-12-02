---
title: "48 — Quantitative Strategies for Asset Allocation and Rebalancing"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/28_Dynamic_Asset_Allocation.md
document_type: document
last_reviewed: 2026-11-30
---
# 48 — Quantitative Strategies for Asset Allocation and Rebalancing

## 48.1 Dynamic Asset Allocation

Dynamic asset allocation (DAA) adjusts portfolio weights in response
to changing market conditions — valuations, momentum, volatility, or
macro economic indicators. Unlike static strategic allocation, DAA is
tactical: it tilts toward assets with favorable near-term prospects.

### 48.1.1 Valuation-based DAA

Uses valuation metrics (price-to-earnings, dividend yield, CAPE ratio,
credit spreads) to identify overvalued or undervalued assets. When
valuations are extreme, reduce exposure; when undervalued, increase it.

### 48.1.2 Momentum-based DAA

Uses trend-following signals (moving averages, time-series momentum)
to adjust exposure. When an asset is above its moving average,
overweight; when below, underweight.

### 48.1.3 Volatility-based DAA

Targets a constant portfolio volatility by adjusting weights inversely
to realized volatility. When volatility rises, reduce exposure; when
it falls, increase exposure.

### 48.1.4 Macro-based DAA

Uses macroeconomic indicators (GDP growth, inflation, interest rates,
credit conditions) to adjust allocation.

## 48.2 Rebalancing Strategies

### 48.2.1 Calendar rebalancing

Rebalance at fixed intervals (monthly, quarterly, annually); simple
but ignores drift.

### 48.2.2 Threshold rebalancing

Rebalance only when weights deviate from target by more than a
threshold; balances tracking error against transaction costs.

### 48.2.3 Volatility rebalancing

Rebalance when portfolio volatility deviates from target; common for
risk-targeting strategies.

### 48.2.4 Optimal rebalancing

Minimize present value of tracking-error costs plus transaction costs
over an infinite horizon; solved by dynamic programming or simulation.

## 48.3 References

- d'Aspremont, "Portfolio optimization with linear and quadratic
  transaction costs", *Annals of Operations Research* 2006.
- Daryanani, *Opportunistic Rebalancing*, Wiley, 2008.
- Perold, "The implementation shortfall", *Journal of Portfolio
  Management* 14(3), 1988.
- Almgren & Chriss, "Optimal execution of portfolio transactions",
  *Journal of Risk* 3(2), 2001.
