---
title: "05 — Designing a Risk Parity Fund: End-to-End Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/05_risk_parity_fund.md
document_type: document
last_reviewed: 2026-11-30
strategy: "risk parity allocates capital so that each asset class contributes equally to portfolio risk. This is achieved by weighting each asset class by inverse volatility, then leveraging the portfolio to target a desired volatility."
---
# 05 — Designing a Risk Parity Fund: End-to-End Case Study

## 5.1 Situation and Mandate

A multi-asset hedge fund wants to launch a **risk parity** strategy targeting institutional investors. The fund will allocate across equities, bonds, commodities, and real estate, weighting each asset class by **inverse volatility** rather than market cap. Target: $1B AUM within 2 years, target volatility 10%, Sharpe ratio > 0.8.

**Strategy:** risk parity allocates capital so that each asset class contributes equally to portfolio risk. This is achieved by weighting each asset class by inverse volatility, then leveraging the portfolio to target a desired volatility.

## 5.2 Asset Class Selection

### 5.2.1 Universe

Select liquid, diversified asset classes:

- **US equities:** S&P 500 (SPY).
- **International equities:** EAFE (EFA), Emerging Markets (EEM).
- **US bonds:** US Aggregate Bond Index (AGG), TIPS (TIP).
- **International bonds:** Developed Markets Bonds (BNDX), Emerging Markets Bonds (EMB).
- **Commodities:** Broad Commodity Index (DBC), Gold (GLD).
- **Real estate:** US REIT Index (VNQ), International REITs (RWX).
- **Cash:** T-bills (SHV).

### 5.2.2 Data requirements

- **Daily returns:** 10 years of daily returns for each asset class.
- **Risk-free rate:** 3-month T-bill rate for Sharpe ratio calculation.
- **Correlation matrix:** correlations between asset classes.
- **Volatility:** realized volatility for each asset class.

## 5.3 Risk Parity Methodology

### 5.3.1 Inverse volatility weighting

The simplest risk parity approach weights each asset class by inverse volatility:

$$w_i = \frac{1/\sigma_i}{\sum_j 1/\sigma_j},$$

where $\sigma_i$ is the volatility of asset class $i$.

**Worked example:**
- US equities: σ = 16%
- US bonds: σ = 5%
- Commodities: σ = 12%
- Real estate: σ = 18%
- Cash: σ = 1%

Weights:
- US equities: (1/0.16) / (6.25 + 20 + 8.33 + 5.56 + 100) = 6.25 / 140.14 = 4.5%
- US bonds: (1/0.05) / 140.14 = 20 / 140.14 = 14.3%
- Commodities: (1/0.12) / 140.14 = 8.33 / 140.14 = 5.9%
- Real estate: (1/0.18) / 140.14 = 5.56 / 140.14 = 4.0%
- Cash: (1/0.01) / 140.14 = 100 / 140.14 = 71.4%

This is too conservative — cash dominates. Need to **leverage** the portfolio to target volatility.

### 5.3.2 Leverage to target volatility

Target portfolio volatility: 10%. The unlevered portfolio has volatility ~2% (dominated by cash). To reach 10%, we need leverage ~5×.

**Leverage calculation:**
- Unlevered volatility: ~2%.
- Target volatility: 10%.
- Leverage factor: 10% / 2% = 5×.

**Levered weights:** multiply each weight by 5:
- US equities: 4.5% × 5 = 22.5%
- US bonds: 14.3% × 5 = 71.5%
- Commodities: 5.9% × 5 = 29.5%
- Real estate: 4.0% × 5 = 20.0%
- Cash: 71.4% × 5 = 357.0% (negative — need to borrow)

This doesn't work — we can't have negative cash. Need a more sophisticated approach.

### 5.3.3 Hierarchical Risk Parity (HRP)

**HRP** (López de Prado 2016) is a more sophisticated risk parity method:

1. **Cluster assets:** group assets by correlation (e.g., using hierarchical clustering).
2. **Allocate within clusters:** weight assets within each cluster by inverse variance.
3. **Allocate across clusters:** weight clusters by inverse cluster variance.

**Advantages:**
- No need for matrix inversion (unstable for correlated assets).
- More stable weights than mean-variance optimization.
- Handles high-dimensional portfolios.

**Implementation:**
1. Compute correlation matrix of asset returns.
2. Perform hierarchical clustering on the correlation matrix.
3. Allocate capital recursively: first across clusters, then within clusters.

## 5.4 Portfolio Construction

### 5.4.1 Weight calculation

Using HRP:

1. **Cluster assets:** group into 3 clusters — equities (US, international), bonds (US, international), alternatives (commodities, real estate, gold).
2. **Allocate across clusters:** equal risk contribution — each cluster gets 33% of risk.
3. **Allocate within clusters:** inverse variance within each cluster.

**Resulting weights (example):**
- US equities: 15%
- International equities: 10%
- US bonds: 25%
- International bonds: 15%
- Commodities: 10%
- Real estate: 15%
- Gold: 5%
- Cash: 5%

### 5.4.2 Rebalancing

- **Frequency:** monthly or quarterly.
- **Threshold:** rebalance when weights deviate > 5% from target.
- **Costs:** transaction costs, market impact, taxes.

### 5.4.3 Leverage

To target 10% volatility:

- **Unlevered volatility:** ~8% (with the above weights).
- **Target volatility:** 10%.
- **Leverage factor:** 10% / 8% = 1.25×.

**Levered portfolio:** use futures or swaps to add leverage. For example, use 25% notional in equity futures to achieve 1.25× leverage.

## 5.5 Risk Management

### 5.5.1 Volatility targeting

- **Target volatility:** 10% annualized.
- **Volatility estimate:** 20-day realized volatility, updated daily.
- **Leverage adjustment:** adjust leverage to maintain target volatility.

### 5.5.2 Drawdown control

- **Maximum drawdown:** 20%.
- **De-risking:** reduce leverage when drawdown exceeds 10%.
- **Recovery:** gradually increase leverage as drawdown recovers.

### 5.5.3 Stress testing

- **Historical scenarios:** 2008 crisis, 2020 COVID crash.
- **Hypothetical scenarios:** equity crash, bond selloff, commodity shock.
- **Reverse stress testing:** find the scenario that causes a given loss.

## 5.6 Economics and Performance

### 5.6.1 Expected return

- **Asset class returns:** equities 8%, bonds 3%, commodities 5%, real estate 6%, cash 2%.
- **Portfolio return:** weighted average ~5.5%.
- **Levered return:** ~6.9% (5.5% × 1.25 leverage).
- **Risk-free rate:** 3%.
- **Excess return:** ~3.9%.

### 5.6.2 Risk metrics

- **Volatility:** 10% (target).
- **Sharpe ratio:** 3.9% / 10% = 0.39 — **below target**.
- **Maximum drawdown:** ~15% (historical).
- **VaR (95%):** ~16% (1.65 × 10%).

### 5.6.3 Improving Sharpe

To improve Sharpe ratio:

- **Add alpha:** tilt toward higher-return assets or strategies.
- **Reduce volatility:** use volatility targeting, drawdown control.
- **Diversify:** add more asset classes, use alternative data.
- **Leverage:** increase leverage to target higher return (but also higher risk).

## 5.7 Implementation

### 5.7.1 Portfolio management

- **Portfolio manager:** responsible for implementing the strategy, monitoring risk, and rebalancing.
- **Trading desk:** executes trades, manages leverage, handles rebalancing.
- **Risk management:** monitors risk metrics, stress tests, and compliance.

### 5.7.2 Technology

- **Data:** daily prices for all asset classes, risk-free rate, corporate actions.
- **Analytics:** HRP algorithm, volatility estimation, risk metrics.
- **Execution:** order management system, broker connectivity, TCA.
- **Reporting:** daily P&L, risk metrics, performance attribution.

### 5.7.3 Operations

- **NAV calculation:** daily NAV, weekly performance reports.
- **Rebalancing:** monthly or quarterly rebalancing.
- **Compliance:** ensure compliance with regulations and fund documents.
- **Investor services:** quarterly reports, annual reports, tax reporting.

## 5.8 Launch Timeline

| Phase | Timeline | Milestones |
|---|---|---|
| Design | Months 1–3 | Strategy design, backtesting, risk analysis |
| Legal | Months 4–6 | Fund formation, regulatory filings, offering documents |
| Operational | Months 7–9 | Fund setup, prime brokerage, technology |
| Launch | Month 10 | Seed capital, first trade, marketing |
| Scale | Months 11–24 | Grow AUM to $1B, expand distribution |

## 5.9 Lessons Learned

1. **Risk parity is not a panacea** — it reduces risk but doesn't eliminate it; Sharpe ratio may be lower than expected.
2. **Leverage is necessary** — without leverage, risk parity is too conservative; leverage is required to target meaningful returns.
3. **Correlation is unstable** — correlations change over time; the strategy must adapt.
4. **Costs matter** — rebalancing costs, financing costs, and transaction costs can erode returns.

## 5.10 References

- López de Prado, M. (2016), "Building Diversified Portfolios that Outperform Out-of-Sample," *Journal of Portfolio Management* 42(4).
- Maillard, S., Roncalli, T., and Teilelbaum, J. (2010), "The Properties of Equally Weighted Risk Contribution Portfolios," *Journal of Portfolio Management* 36(4).
- Bridgewater Associates, "All Weather" strategy.
- AQR Capital, risk parity research.
- BlackRock, risk parity ETFs.
