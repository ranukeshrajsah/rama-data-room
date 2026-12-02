---
title: "13 — Multi-Period Portfolio Optimization and Dynamic Programming"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/13_Multi_Period_Optimization.md
document_type: document
last_reviewed: 2026-11-30
---
# 13 — Multi-Period Portfolio Optimization and Dynamic Programming

## 13.1 From Static to Dynamic

Static portfolio optimization (MVO, BL, risk parity) assumes a single
period with known parameters. Real portfolio management is dynamic:
parameters evolve, transaction costs matter, and the optimal decision
today depends on the state tomorrow. Multi-period optimization accounts
for these dynamics explicitly.

### 13.1.1 The multi-period problem

The investor maximizes expected utility of terminal wealth:

$$\max_{\{\mathbf{w}_t\}} \mathbb{E}\left[U(W_T)\right],$$

where $W_T$ is terminal wealth, $U$ is utility (e.g., CRRA), and
$\mathbf{w}_t$ are portfolio weights at each time $t$. The problem is
solved by backward induction (dynamic programming): at each time $t$,
the optimal decision depends on the current state (wealth, holdings,
market parameters) and the expected future value function.

### 13.1.2 State variables

The state at time $t$ includes:

- **Wealth**: current portfolio value.
- **Holdings**: current asset weights or shares.
- **Market parameters**: expected returns, volatilities, correlations
  (which may be time-varying or stochastic).
- **Transaction costs**: current cost of trading (which may depend on
  market conditions).

## 13.2 Dynamic Programming Solution

The Bellman equation for the multi-period problem:

$$V_t(W_t, \mathbf{w}_t) = \max_{\mathbf{w}_{t+1}} \left\{
\mathbb{E}\left[U(W_{t+1}) | W_t, \mathbf{w}_t, \mathbf{w}_{t+1}\right]
+ \beta V_{t+1}(W_{t+1}, \mathbf{w}_{t+1})\right\},$$

where $\beta$ is the discount factor. The solution proceeds backward
from the terminal condition $V_T = U(W_T)$.

### 13.2.1 Continuous-time formulation

In continuous time, the problem becomes a stochastic control problem
solved by Hamilton-Jacobi-Bellman (HJB) equations. For CRRA utility
$U(W) = W^{1-\gamma}/(1-\gamma)$ and geometric Brownian motion returns,
the optimal policy has a closed-form solution: the Merton (1969)
portfolio.

### 13.2.2 Discrete-time implementation

In practice, multi-period optimization is implemented via:

- **Dynamic programming**: backward induction on a discretized state
  space; computationally intensive but exact.
- **Monte Carlo simulation**: simulate future scenarios and optimize
  expected utility; flexible but computationally intensive.
- **Approximate dynamic programming**: use parametric approximations
  to the value function; balances accuracy and tractability.

## 13.3 The Merton Problem

Merton (1969) solved the continuous-time portfolio problem for an
investor with CRRA utility and access to a risk-free asset and risky
assets with constant parameters. The optimal portfolio is constant
over time:

$$\mathbf{w}^* = \frac{1}{\gamma}\boldsymbol{\Sigma}^{-1}
(\boldsymbol{\mu} - r_f\mathbf{1}),$$

— the tangency portfolio scaled by risk aversion. This is the
continuous-time analogue of the Kelly criterion.

### 13.3.1 Extensions

- **Stochastic volatility**: when volatility is stochastic, the
  optimal portfolio adjusts to current volatility — trade less when
  volatility is high.
- **Stochastic expected returns**: when expected returns are
  time-varying, the optimal portfolio adjusts to current expectations.
- **Transaction costs**: when trading has costs, the optimal portfolio
  trades less frequently; the no-trade region widens.
- **Constraints**: when there are constraints (leverage limits, short-
  sale constraints), the optimal portfolio is constrained Merton.

## 13.4 Transaction Costs and the No-Trade Region

Transaction costs create a **no-trade region**: a range of portfolio
weights around the target where the cost of rebalancing exceeds the
benefit. The optimal policy is to trade only when weights exit the
no-trade region, not continuously.

### 13.4.1 The no-trade region width

The width of the no-trade region depends on:

- **Transaction cost**: higher costs → wider region.
- **Volatility**: higher volatility → narrower region (weights drift
  faster, so rebalancing is more urgent).
- **Risk aversion**: higher risk aversion → narrower region (more
  important to stay close to target).
- **Horizon**: longer horizon → wider region (more time to amortize
  transaction costs).

### 13.4.2 Practical implementation

The no-trade region is typically implemented as threshold bands:
rebalance only when weights deviate from target by more than a
threshold. The threshold is calibrated to balance tracking error
against transaction costs (see 06).

## 13.5 References

- Merton, "Lifetime portfolio selection under uncertainty: the
  continuous-time case", *Review of Economics and Statistics* 51(3),
  1969.
- Davis & Norman, "Portfolio selection with transaction costs",
  *Mathematics of Operations Research* 15(4), 1990.
- Morton & Pliska, "Optimal portfolio management with transaction
  costs: an alternative derivation", *Finance and Stochastics* 1(3),
  1997.
- Gârleanu & Pedersen, "Dynamic trading with predictable returns and
  transaction costs", *Journal of Finance* 68(6), 2013.
