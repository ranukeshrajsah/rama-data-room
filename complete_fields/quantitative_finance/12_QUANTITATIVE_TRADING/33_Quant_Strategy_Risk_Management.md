---
title: "29 — Risk Management for Quantitative Trading Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/33_Quant_Strategy_Risk_Management.md
document_type: document
last_reviewed: 2026-11-30
---
# 29 — Risk Management for Quantitative Trading Strategies

## 29.1 Trading Risk Framework

Quantitative trading strategies face multiple risk types: market risk
(price movements), model risk (strategy doesn't work as expected),
execution risk (can't trade as planned), operational risk (system
failures), and liquidity risk (can't exit positions).

### 29.1.1 Market risk

Market risk is the risk of losses from adverse price movements. For
quantitative strategies, this includes: (i) directional risk (long/short
exposure), (ii) factor risk (exposure to value, momentum, etc.), (iii)
volatility risk (exposure to vol changes), and (iv) correlation risk
(exposure to correlation changes).

### 29.1.2 Model risk

Model risk is the risk that the strategy's model is wrong: (i) signal
error (the signal doesn't predict returns), (ii) parameter error
(wrong parameters), (iii) implementation error (code doesn't match
model), and (iv) regime change (model stops working).

### 29.1.3 Execution risk

Execution risk is the risk that trades can't be executed as planned:
(i) liquidity risk (can't trade at desired price), (ii) timing risk
(price moves before trade executes), (iii) technology risk (system
failures), and (iv) counterparty risk (broker/venue defaults).

### 29.1.4 Operational risk

Operational risk is the risk of losses from operational failures:
(i) system failures, (ii) data errors, (iii) human error, (iv) fraud,
and (v) regulatory violations.

## 29.2 Risk Metrics for Trading

### 29.2.1 VaR and ES

VaR and ES measure market risk; they are the standard metrics for
trading risk limits.

### 29.2.2 Drawdown

Maximum drawdown measures the largest peak-to-trough decline; it is
the key metric for strategy risk.

### 29.2.3 Sharpe and Sortino

Sharpe and Sortino ratios measure risk-adjusted returns; they are
used to compare strategies and allocate capital.

### 29.2.4 Capacity

Capacity is the maximum capital a strategy can deploy; it is a key
constraint on strategy scalability.

## 29.3 Risk Management Practices

### 29.3.1 Position limits

Limit position sizes, sector exposures, factor exposures, and total
exposure; enforce limits in real-time.

### 29.3.2 Stop-losses

Use stop-losses to limit losses on individual positions and the
portfolio; stop-losses are typically based on VaR, drawdown, or
price levels.

### 29.3.3 Hedging

Hedge market risk with derivatives, factor overlays, or diversification;
hedging reduces risk but also reduces return.

### 29.3.4 Monitoring

Monitor positions, risk metrics, and performance in real-time; detect
anomalies and respond quickly.

## 29.4 References

- Grinold & Kahn, *Active Portfolio Management*, McGraw-Hill, 2000.
- López de Prado, *Advances in Financial Machine Learning*, Wiley,
  2018.
- Jorion, *Value at Risk*, McGraw-Hill, 2007.
- Cartea, Jaimungal, Penalva, *Algorithmic and High-Frequency Trading*,
  Cambridge UP, 2015.
