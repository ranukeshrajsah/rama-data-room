---
title: "20 — Algorithmic Execution and Smart Order Routing"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/20_Algorithmic_Execution_Smart_Routing.md
document_type: document
last_reviewed: 2026-11-30
---
# 20 — Algorithmic Execution and Smart Order Routing

## 20.1 Smart Order Routing

Smart order routing (SOR) directs orders to the venue that offers the
best execution price, considering price, liquidity, and fees. Modern
SOR uses machine learning to predict which venue will provide the best
execution for each order.

### 20.1.1 Venue selection

SOR considers multiple venues:

- **Lit exchanges**: public order books (NYSE, NASDAQ, CME).
- **Dark pools**: private order books that do not display orders.
- **Internalization**: broker-dealer internalization of retail orders.
- **Off-exchange venues**: alternative trading systems (ATSs),
  internalized trades.

### 20.1.2 SOR algorithms

- **Price-based**: route to the venue with the best price.
- **Liquidity-based**: route to the venue with the most liquidity.
- **Fee-based**: route to the venue with the lowest fees.
- **Hybrid**: combine price, liquidity, and fee considerations.

## 20.2 Algorithmic Execution

Algorithmic execution breaks large orders into smaller child orders
to minimize market impact and timing risk. Common algorithms:

### 20.2.1 TWAP (Time-Weighted Average Price)

Trade at a constant rate over the execution horizon; minimizes timing
risk but ignores price and volume.

### 20.2.2 VWAP (Volume-Weighted Average Price)

Trade proportional to historical volume; minimizes market impact by
trading when liquidity is high.

### 20.2.3 POV (Percent of Volume)

Trade a fixed percentage of market volume; adapts to changing liquidity.

### 20.2.4 Implementation Shortfall

Minimize the difference between the decision price and the execution
price; accounts for market impact, timing risk, and opportunity cost.

## 20.3 Machine Learning Execution

Modern execution uses machine learning to:

- **Predict short-term price movements**: trade when the predicted
  impact is favorable.
- **Optimize order routing**: choose the best venue for each order.
- **Adapt to market conditions**: adjust execution strategy based on
  volatility, liquidity, and order flow.
- **Learn from execution data**: improve execution over time based
  on realized vs. expected outcomes.

## 20.4 References

- Perold, "The implementation shortfall: paper versus reality",
  *Journal of Portfolio Management* 14(3), 1988.
- Almgren & Chriss, "Optimal execution of portfolio transactions",
  *Journal of Risk* 3(2), 2001.
- Cartea, Jaimungal, Penalva, *Algorithmic and High-Frequency Trading*,
  Cambridge UP, 2015.
- Kissell & Glantz, *Optimal Trading Strategies*, Academic Press, 2003.
