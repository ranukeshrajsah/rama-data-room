---
title: "06 — Rebalancing Rules, Transaction Costs, and Turnover Management"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/06_Rebalancing_Transaction_Costs.md
document_type: document
last_reviewed: 2026-11-30
---
# 06 — Rebalancing Rules, Transaction Costs, and Turnover Management

## 6.1 The Rebalancing Problem

A portfolio's weights drift as asset returns differ — winners grow as a
fraction of the portfolio, losers shrink. Without intervention, a 60/40
portfolio that starts at 60% stocks will become 70% stocks after a strong
equity year, changing its risk profile. Rebalancing restores the target
weights, but it has costs: bid-ask spreads, commissions, market impact,
and taxes. The rebalancing problem is the trade-off between maintaining
the target allocation (tracking error) and minimizing transaction costs
(turnover).

## 6.2 Rebalancing Rules

### 6.2.1 Calendar rebalancing

The simplest rule: rebalance at fixed intervals (monthly, quarterly,
annually). Advantages: predictable, easy to implement, no monitoring
required. Disadvantages: ignores how far weights have drifted — may
rebalance when unnecessary (low turnover cost) or fail to rebalance when
needed (high tracking error).

### 6.2.2 Threshold rebalancing (band rebalancing)

Rebalance only when a weight deviates from target by more than a
threshold $b$: $|w_i - w_i^*| > b$. This is the most common practical
rule. The threshold is typically set as a fraction of the target weight
(e.g., ±20% relative, so a 10% target has a 8–12% band) or an absolute
band (e.g., ±5 percentage points).

Threshold rebalancing has a natural cost-tracking-error trade-off: wider
bands → less turnover but more tracking error; narrower bands → more
turnover but tighter tracking. The optimal band depends on transaction
costs, volatility, and the cost of tracking error.

### 6.2.3 Volatility rebalancing

Rebalance when portfolio volatility deviates from target by more than a
threshold. This is common for risk-targeting strategies (risk parity,
volatility targeting) where the objective is a volatility target rather
than fixed weights. The rule triggers when realized volatility exceeds
or falls below the target band.

### 6.2.4 Optimal rebalancing (dynamic programming)

The theoretically optimal rebalancing rule minimizes the present value of
tracking-error costs plus transaction costs over an infinite horizon.
This is a stochastic control problem solvable by dynamic programming or
simulation. The optimal rule is typically a threshold rule with
state-dependent bands — wider bands when transaction costs are high or
volatility is low, narrower when costs are low or volatility is high.

## 6.3 Transaction Cost Modeling

### 6.3.1 Components of transaction cost

- **Bid-ask spread**: the difference between buy and sell prices; for
  liquid equities ~0.05–0.10%, for less liquid assets ~0.5–2%.
- **Commissions and fees**: explicit trading costs; typically 0.01–0.10%
  for institutional trades.
- **Market impact**: the price move caused by the trade itself; modeled
  by the square-root law (see 07 and 13):
  $I(Q) \approx Y\sigma\sqrt{Q/V}$, where $Q$ is trade size, $V$ is
  daily volume, $\sigma$ is volatility, and $Y \approx 0.5$–$1$.
- **Opportunity cost**: the cost of not trading (for patient execution)
  or of trading too fast (for urgent execution).
- **Tax**: capital gains taxes on realized gains; can be 15–35% depending
  on jurisdiction and holding period.

### 6.3.2 Cost as a function of trade size

For small trades, costs are dominated by the bid-ask spread (linear in
trade size). For large trades, market impact dominates (square-root in
trade size). The total cost function is approximately:

$$C(Q) \approx \frac{S}{2}Q + Y\sigma\sqrt{\frac{Q}{V}}Q,$$

where $S$ is the bid-ask spread (as a fraction) and the second term is
the market-impact cost. For a $1M trade in a stock with $100M daily
volume, 2% daily volatility, and 0.1% spread: spread cost = $500, impact
cost ≈ $0.7M \times 0.02 \times \sqrt{0.01} \times 0.01 \approx $1,400 —
impact is small for liquid stocks but dominates for large or illiquid
trades.

## 6.4 Turnover and Cost Budgets

Turnover is the fraction of the portfolio traded per period:

$$\text{Turnover} = \frac{1}{2}\sum_i |w_i^{\text{new}} - w_i^{\text{old}}|.$$

A 10% turnover means 10% of the portfolio is bought and 10% is sold.
Typical turnover rates:

- **Buy-and-hold**: ~0% (no rebalancing)
- **Annual rebalancing**: 10–30%
- **Quarterly rebalancing**: 20–50%
- **Monthly rebalancing**: 30–80%
- **Daily rebalancing**: 100–300%

The cost of turnover is approximately $\text{Turnover} \times \text{cost
per unit}$ — for a 20% turnover at 0.2% cost, annual cost is 0.04% —
small for liquid assets but significant for high-turnover strategies or
illiquid assets.

### 6.4.1 Tax-aware rebalancing

Taxes complicate rebalancing because selling winners realizes capital
gains (taxed) while selling losers realizes capital losses (tax-deductible
in many jurisdictions). Tax-aware rebalancing strategies:

- **Tax-loss harvesting**: sell losers to realize losses, use losses to
  offset gains elsewhere.
- **Lot selection**: sell specific lots (highest-cost basis for losses,
  lowest-cost basis for gains) to optimize tax outcomes.
- **Wash sale rules**: cannot repurchase a security within 30 days of
  selling at a loss (US rule); must wait or buy a similar but not
  substantially identical security.
- **Asset location**: hold tax-inefficient assets (bonds, high-turnover
  strategies) in tax-advantaged accounts (IRA, 401k) and tax-efficient
  assets (stocks, index funds) in taxable accounts.

## 6.5 Tracking Error and Rebalancing Bands

The tracking error of a portfolio relative to its target is the standard
deviation of the active return:

$$\text{TE} = \sqrt{(\mathbf{w} - \mathbf{w}^*)^\top\boldsymbol{\Sigma}
(\mathbf{w} - \mathbf{w}^*)}.$$

For a rebalancing rule with band $b$, the tracking error is approximately
proportional to $b$ — wider bands → larger tracking error. The optimal
band balances tracking error against transaction costs:

$$\min_b \left[\text{TE}(b)^2 + \lambda \cdot \text{Cost}(b)\right],$$

where $\lambda$ reflects the relative importance of tracking error vs.
cost. For most institutional portfolios, the optimal band is 5–20% of
the target weight — e.g., a 10% target weight has a 8–12% band.

## 6.6 Rebalancing in Practice

### 6.6.1 For long-term investors

Annual or semi-annual rebalancing is typical for buy-and-hold investors.
The goal is to maintain the strategic asset allocation (e.g., 60/40) while
minimizing turnover and taxes. Threshold rebalancing with wide bands
(±20% relative) is common — only rebalance when weights drift significantly.

### 6.6.2 For tactical and quantitative investors

Monthly or quarterly rebalancing is typical for factor strategies, risk
parity, and quantitative models. The goal is to maintain factor exposure
or risk targets while controlling turnover. Narrower bands (±10% relative)
are common, with transaction-cost-aware optimization.

### 6.6.3 For high-frequency and market-neutral strategies

Daily or continuous rebalancing is typical for statistical arbitrage,
market making, and high-frequency strategies. Turnover can exceed 100%
daily, but transaction costs are managed through execution algorithms
(see 12) and maker-taker rebate structures.

## 6.7 References

d'Aspremont, "Portfolio optimization with linear and quadratic
transaction costs", *Annals of Operations Research* 2006.

Daryanani, *Opportunistic Rebalancing: A New Paradigm for Wealth
Managers*, Wiley, 2008.

Perold, "The implementation shortfall: paper versus reality", *Journal
of Portfolio Management* 14(3), 1988.

Almgren & Chriss, "Optimal execution of portfolio transactions", *Journal
of Risk* 3(2), 2001 (execution cost modeling).
