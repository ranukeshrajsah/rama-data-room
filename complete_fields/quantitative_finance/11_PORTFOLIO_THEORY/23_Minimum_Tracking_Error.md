---
title: "23 — Minimum Tracking Error and Benchmark-Relative Management"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/23_Minimum_Tracking_Error.md
document_type: document
last_reviewed: 2026-11-30
---
# 23 — Minimum Tracking Error and Benchmark-Relative Management

## 23.1 Tracking Error

Tracking error is the standard deviation of active return (portfolio
return minus benchmark return). It measures how closely the portfolio
tracks its benchmark; lower tracking error means closer tracking.

### 23.1.1 Tracking error formula

For a portfolio with weights $
\mathbf{w}$ and benchmark weights $\mathbf{w}_b$, tracking error is

$$\text{TE} = \sqrt{(\mathbf{w} - \mathbf{w}_b)^\top\boldsymbol{\Sigma}
(\mathbf{w} - \mathbf{w}_b)}.$$

For a fully invested portfolio ($\mathbf{1}^\top\mathbf{w} =
\mathbf{1}^\top\mathbf{w}_b = 1$), TE depends only on active weights
$\mathbf{w} - \mathbf{w}_b$.

### 23.1.2 Tracking error targets

- **Index funds**: TE < 0.5% (closely track the index).
- **Enhanced index**: TE 1–3% (moderate active bets).
- **Active management**: TE 3–10% (significant active bets).
- **Hedge funds**: TE > 10% or market-neutral (TE relative to cash).

## 23.2 Minimum Tracking Error (MTE)

Minimum tracking error optimization minimizes TE subject to constraints:

$$\min_{\mathbf{w}} \text{TE}^2 \quad \text{s.t.} \quad
\mathbf{1}^\top\mathbf{w} = 1, \; \mathbf{w}^\top\boldsymbol{\mu} \ge
\mu^*, \; \mathbf{w} \ge 0.$$

MTE is the benchmark-relative analogue of minimum variance; it produces
portfolios that track the benchmark closely while meeting return or
other constraints.

### 23.2.1 Applications

- **Index funds**: MTE minimizes tracking error for index replication.
- **Enhanced index**: MTE with return constraints adds active tilts
  while controlling tracking error.
- **Liability-driven investing**: MTE relative to liabilities minimizes
  surplus risk.

## 23.3 Active Share

Active share measures the fraction of the portfolio that differs from
the benchmark:

$$\text{Active share} = \frac{1}{2}\sum_i |w_i - w_{b,i}|.$$

Active share ranges from 0% (identical to benchmark) to 100% (completely
different). It is a simpler measure than tracking error and is less
sensitive to correlations.

## 23.4 References

- Clarke, de Silva, Thorley, "Portfolio management and performance
  attribution", *Journal of Portfolio Management* 28(4), 2002.
- Cremers & Petajisto, "How active is your fund manager? A new
  measure that predicts performance", *Review of Financial Studies*
  22(9), 2009.
- Grinold & Kahn, *Active Portfolio Management*, McGraw-Hill, 2000.
