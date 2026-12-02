---
title: "04 — Risk Parity and All-Weather Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/04_Risk_Parity_and_All_Weather.md
document_type: document
last_reviewed: 2026-11-30
---
# 04 — Risk Parity and All-Weather Strategies

## 4.1 The Risk Parity Principle

Risk parity is a portfolio construction methodology that allocates capital
not to equalize *dollar* exposure but to equalize *risk* contribution. In a
risk-parity portfolio, each asset (or asset class) contributes equally to
total portfolio volatility. The intuition: if equities are 10× more volatile
than bonds, a dollar-neutral portfolio is dominated by equity risk; a
risk-parity portfolio holds ~10× more bonds than equities so that each
contributes the same amount of risk.

The formal definition uses the Euler decomposition of portfolio variance.
For weights $\mathbf{w}$ and covariance matrix $\boldsymbol{\Sigma}$,
portfolio variance is $\sigma_p^2 = \mathbf{w}^\top\boldsymbol{\Sigma}\mathbf{w}$,
and the risk contribution of asset $i$ is

$$RC_i = w_i \frac{(\boldsymbol{\Sigma}\mathbf{w})_i}{\sigma_p}.$$

Risk parity requires $RC_i = RC_j$ for all $i,j$, i.e., all assets
contribute equally to portfolio risk. This is achieved by solving:

$$\min_{\mathbf{w}} \sum_i \sum_j (RC_i - RC_j)^2 \quad \text{s.t.} \quad
\mathbf{1}^\top\mathbf{w} = 1, \; w_i \ge 0,$$

or equivalently by finding weights proportional to inverse volatility
(in the uncorrelated case) or inverse marginal contribution to risk (in
the correlated case).




## 4.2 The Bridgewater All-Weather Strategy

The canonical risk-parity implementation is Bridgewater Associates'
**All-Weather** strategy, launched in 1996. The strategy holds four asset
classes — stocks, long-term bonds, intermediate-term bonds, and commodities
— in proportions that equalize risk contribution across economic regimes:

- **Growth up / inflation up**: commodities and inflation-linked bonds
  perform well.
- **Growth up / inflation down**: equities and nominal bonds perform well.
- **Growth down / inflation up**: commodities and inflation-linked bonds
  perform well.
- **Growth down / inflation down**: nominal bonds perform best.

By holding all four in risk-balanced proportions, the portfolio is designed
to perform reasonably in all regimes rather than betting on one. The
strategy uses leverage to target a desired volatility (typically 10–15%)
because the unlevered risk-parity portfolio is very low volatility
(~5–7%) — leverage is needed to make it competitive with equity returns.

### 4.2.1 Historical performance

All-Weather has delivered roughly 8–10% annualized returns with ~10%
volatility over long horizons, giving a Sharpe ratio of ~0.7–0.9 —
competitive with equities (~0.5) and far better than bonds (~0.4). Its
key advantage is drawdown control: in 2008, while equities fell 37%,
All-Weather reportedly fell only ~4% because the bond and commodity
allocations provided offsetting gains. The strategy's weakness is
prolonged low-growth, low-inflation environments where all risk assets
underperform.

## 4.3 Risk Parity vs. Equal Weight vs. Market Cap

The contrast with traditional allocation:

| Method | Stocks:Bonds (typical) | Risk profile | Return profile |
|---|---|---|---|
| Market cap (60/40) | 60:40 | Equity-dominated | Higher return, higher vol |
| Equal weight | 50:50 | Still equity-dominated (stocks more volatile) | Similar to market cap |
| Risk parity | 15:85 to 30:70 | Balanced | Lower return, much lower vol |

A 60/40 portfolio has ~90% of its risk from equities; a risk-parity
portfolio has ~50% from each. This is why risk parity has lower expected
return (less equity exposure) but much better risk-adjusted returns and
drawdown control.

## 4.4 Implementation Details

### 4.4.1 Volatility estimation

Risk parity requires volatility estimates. The standard approach uses
exponentially weighted moving averages (EWMA) or GARCH models with
half-lives of 20–60 days. Long-term averages (3–5 years) are more stable
but react slowly to regime changes. The choice involves a bias-variance
tradeoff: shorter windows are more responsive but noisier.

### 4.4.2 Correlation estimation

Correlations are harder to estimate than volatilities and are more
unstable. Risk parity is sensitive to correlation estimates — a
correlation of 0.3 vs. 0.6 between stocks and bonds changes optimal
weights substantially. Practitioners often use long-term average
correlations or shrinkage estimators (Ledoit-Wolf) to stabilize estimates.

### 4.4.3 Leverage

Unlevered risk parity is too conservative for most investors (5–7%
volatility is below the equity risk premium's compensation). Leverage
via futures, swaps, or margin is used to target a desired volatility.
The leverage ratio is typically 1.5–2.5× for a 10–15% target volatility.
This introduces financing costs and counterparty risk that must be
budgeted.

### 4.4.4 Rebalancing

Risk parity requires frequent rebalancing because weights drift as
volatilities and correlations change. Monthly rebalancing is typical;
more frequent rebalancing improves tracking but increases transaction
costs. The turnover is moderate — less than momentum, more than buy-and-
hold.

## 4.5 Risk Parity Across Asset Classes

The canonical risk-parity universe includes:

- **Equities**: US, international developed, emerging markets — often
  treated as one or two buckets.
- **Bonds**: government bonds (US Treasuries, international sovereigns),
  investment-grade credit, high-yield credit.
- **Commodities**: broad commodity index or sector-specific (energy,
  metals, agriculture).
- **Real assets**: REITs, infrastructure, timberland.
- **Alternatives**: hedge funds, private equity (often excluded due to
  illiquidity and stale pricing).

The number of buckets matters: too few (4) misses diversification;
too many (50+) creates estimation noise. The typical sweet spot is 5–15
buckets.

## 4.6 Critiques and Limitations

- **Correlation instability**: risk parity assumes correlations are
  stable; in crises, correlations spike toward 1, undermining the
  diversification benefit. 2008 showed risk parity working because
  stocks and bonds were negatively correlated; 2022 showed the opposite
  when both fell together.
- **Leverage risk**: the strategy relies on leverage; in a crisis,
  financing costs can spike and margin calls can force deleveraging
  at the worst time.
- **Crowding**: as risk parity grew to ~$500B+ in assets, the strategy
  itself became a factor — correlations between risk-parity funds
  increased, reducing diversification.
- **Return drag**: the lower equity exposure means lower expected
  return than 60/40 in bull markets; investors may abandon the strategy
  after prolonged underperformance.
- **Volatility targeting**: many implementations target a fixed
  volatility; this introduces procyclicality — selling risk assets when
  volatility rises, buying when it falls — which can amplify market
  moves.

## 4.7 Risk Parity in Practice

Commercial risk-parity products include:

- **Invesco Balanced-Risk Allocation (BAL)**: a mutual fund implementing
  risk parity across global equities, bonds, commodities, and real
  estate.
- **AQR Risk Parity**: institutional strategy with dynamic risk budgeting.
- **PanAgora Risk Parity**: multi-asset risk parity with factor
  overlays.
- **Bridgewater All Weather**: the original, available via mutual funds
  and separately managed accounts.

These products typically charge 0.5–1.0% annually and have delivered
Sharpe ratios of 0.7–1.0 over long horizons — competitive with equities
but with lower drawdowns.

## 4.8 References

- Maillard, Roncalli, Teiletche, "On the properties of equally weighted
  risk contributions portfolios", *Journal of Portfolio Management*
  36(4), 2010.
- Roncalli, *Introduction to Risk Parity and Budgeting*, Chapman & Hall,
  2013.
- Qian, "Risk parity portfolios: efficient portfolios through true
  diversification", *Journal of Investing* 14(3), 2005.
- Asness, Frazzini, Pedersen, "Leverage aversion and risk parity",
  *Financial Analysts Journal* 68(1), 2012.
- Bridgewater Associates, "All Weather" strategy documentation (proprietary).
