---
title: "26 — Risk Budgeting and Risk Parity for Traders"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/26_Risk_Budgeting_Trading.md
document_type: document
last_reviewed: 2026-11-30
---
# 26 — Risk Budgeting and Risk Parity for Traders

## 26.1 Risk Budgeting Framework

Risk budgeting allocates risk capital across strategies or positions
to maximize portfolio Sharpe ratio. Unlike capital allocation (which
allocates dollars), risk budgeting allocates risk contributions.

### 26.1.1 Risk contribution

The risk contribution of position $i$ to portfolio variance is

$$RC_i = w_i \frac{(\boldsymbol{\Sigma}\mathbf{w})_i}{\sigma_p},$$

where $\mathbf{w}$ is the weight vector, $\boldsymbol{\Sigma}$ is the
covariance matrix, and $\sigma_p$ is portfolio volatility. Risk
contributions sum to total portfolio risk.

### 26.1.2 Risk budgeting rules

- **Equal risk contribution (ERC)**: each position contributes equally
  to portfolio risk; the risk-parity rule.
- **Proportional risk contribution**: risk contributions proportional
  to expected returns; the "risk-adjusted" rule.
- **Volatility targeting**: scale positions to target portfolio
  volatility; reduces exposure in high-vol regimes.

## 26.2 Risk Parity for Traders

Risk parity is particularly useful for traders because:

- **Diversification**: equal risk contribution maximizes diversification.
- **Robustness**: less sensitive to return estimates than MVO.
- **Scalability**: works for any number of positions.

### 26.2.1 Implementation

Risk parity is implemented by solving for weights that equalize risk
contributions:

$$\min_{\mathbf{w}} \sum_i \sum_j (RC_i - RC_j)^2 \quad \text{s.t.}
\quad \mathbf{1}^\top\mathbf{w} = 1, \; w_i \ge 0.$$

For uncorrelated assets, weights are proportional to inverse volatility;
for correlated assets, weights account for correlations.

## 26.3 Risk Budgeting in Practice

### 26.3.1 For prop desks

Prop desks use risk budgeting to allocate capital across strategies:
each strategy gets a risk budget proportional to its expected Sharpe
ratio and capacity. Strategies with higher Sharpe get more risk budget.

### 26.3.2 For hedge funds

Hedge funds use risk budgeting to allocate capital across positions:
each position gets a risk budget proportional to its expected return
and conviction. Positions with higher conviction get more risk budget.

### 26.3.3 For multi-strategy funds

Multi-strategy funds use risk budgeting to allocate capital across
strategies: each strategy gets a risk budget proportional to its
historical performance and current capacity. Strategies with declining
performance get less risk budget.

## 26.4 References

- Maillard, Roncalli, Teiletche, "On the properties of equally weighted
  risk contributions portfolios", *Journal of Portfolio Management*
  36(4), 2010.
- Roncalli, *Introduction to Risk Parity and Budgeting*, Chapman & Hall,
  2013.
- Qian, "Risk parity portfolios: efficient portfolios through true
  diversification", *Journal of Investing* 14(3), 2005.
- Grinold & Kahn, *Active Portfolio Management*, McGraw-Hill, 2000.
