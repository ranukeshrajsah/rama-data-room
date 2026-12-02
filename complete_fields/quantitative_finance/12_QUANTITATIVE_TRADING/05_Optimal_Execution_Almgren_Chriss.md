---
title: "05 — Optimal Execution: Almgren-Chriss and Beyond"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/05_Optimal_Execution_Almgren_Chriss.md
document_type: document
last_reviewed: 2026-11-30
---
# 05 — Optimal Execution: Almgren-Chriss and Beyond

## 5.1 The Execution Problem

Optimal execution is the problem of trading a large position over time
to minimize the total cost — the sum of market impact, timing risk, and
opportunity cost. The challenge: trading too fast → high market impact;
trading too slow → high timing risk (the price may move against you).

The Almgren-Chriss (2000, 2001) model is the canonical framework. It
treats execution as an optimal control problem: choose the trading rate
to minimize expected cost plus risk aversion penalty on variance.

## 5.2 The Almgren-Chriss Model

### 5.2.1 Setup

The trader must execute a position of size $X$ over time horizon $T$.
The trading rate is $v(t)$ (shares per unit time), and the remaining
position is $x(t) = X - \int_0^t v(s)ds$. The price follows an arithmetic
Brownian motion with drift:

$$dS_t = \alpha dt + \sigma dW_t,$$

where $\alpha$ is the drift (expected return) and $\sigma$ is volatility.

The execution cost has two components:

- **Market impact**: permanent impact $g(v) = \gamma v$ (linear in
  trading rate) and temporary impact $h(v) = \eta v$ (linear in
  trading rate). The total impact cost is
  $\int_0^T [\gamma v(t) + \eta v(t)]v(t)dt = \int_0^T (\gamma + \eta)v^2(t)dt$.
- **Timing risk**: the variance of the remaining position's value,
  $\sigma^2 \int_0^T x(t)^2 dt$.

The objective is to minimize expected cost plus risk aversion penalty:

$$\min_v \mathbb{E}[\text{Cost}] + \lambda \sigma^2 \int_0^T x(t)^2 dt,$$

where $\lambda$ is risk aversion.

### 5.2.2 The optimal trajectory

The optimal trading rate is

$$v^*(t) = \frac{X}{T}\left[1 + \frac{\lambda\sigma^2 T^2}{2\eta}
\left(1 - \frac{2t}{T}\right)\right],$$

or equivalently, the optimal remaining position is

$$x^*(t) = X\left[1 - \frac{t}{T} - \frac{\lambda\sigma^2 T^2}{2\eta}
\frac{t}{T}\left(1 - \frac{t}{T}\right)\right].$$

The trajectory is U-shaped: trade faster at the beginning and end,
slower in the middle. The intuition: trading early reduces timing risk
(less time exposed to price moves); trading late reduces market impact
(the remaining position is smaller). The optimal balance depends on
$\lambda\sigma^2T^2/\eta$ — higher volatility or risk aversion → faster
trading; higher impact cost → slower trading.

### 5.2.3 The efficient frontier

For each risk aversion $\lambda$, there is an optimal trajectory with
a corresponding expected cost and variance. Plotting cost vs. variance
gives the **efficient frontier** of execution — the best achievable
cost for each level of timing risk. The frontier is hyperbolic:

$$\text{Var} = \frac{X^2\sigma^2 T}{3} - \frac{2\eta}{\lambda}
(\text{Cost} - \text{Cost}_{\min}),$$

where $\text{Cost}_{\min}$ is the cost of the minimum-variance
trajectory (immediate execution).

## 5.3 Extensions

### 5.3.1 Nonlinear impact

The linear impact model is a simplification; real impact is often
concave (square-root law). Extensions use $h(v) = \eta v^{3/2}$ or
$h(v) = \eta v^{1/2}$, leading to different optimal trajectories.

### 5.3.2 Stochastic volatility

When volatility is stochastic (GARCH, stochastic volatility models),
the optimal trajectory adapts to current volatility — trade faster when
volatility is high, slower when low. This is the "alpha-seeking"
execution problem.

### 5.3.3 Multiple assets

For portfolio execution, the problem extends to multiple assets with
correlated returns and impacts. The optimal trajectory accounts for
diversification across assets and cross-impact effects.

### 5.3.4 Dark pools and hidden liquidity

Dark pools allow trading without displaying orders, reducing market
impact but increasing adverse selection. Optimal execution allocates
trades between lit and dark venues based on the trade-off between
impact cost and adverse selection cost.

## 5.4 Practical Implementation

### 5.4.1 VWAP and TWAP

The simplest execution algorithms:

- **TWAP** (time-weighted average price): trade at constant rate over
  the horizon; minimizes timing risk but ignores price and volume.
- **VWAP** (volume-weighted average price): trade proportional to
  historical volume; minimizes market impact by trading when liquidity
  is high.

VWAP is the industry standard for institutional execution; TWAP is used
for smaller orders or when volume data is unavailable.

### 5.4.2 Implementation shortfall

The implementation shortfall (Perold 1988) measures the difference
between the decision price and the actual execution price:

$$\text{IS} = \sum_i (P_i^{\text{exec}} - P_i^{\text{decision}}) \times Q_i,$$

where $P_i^{\text{exec}}$ is the average execution price and
$P_i^{\text{decision}}$ is the price when the decision to trade was
made. IS decomposes into market impact, timing risk, and opportunity
cost.

### 5.4.3 Machine learning execution

Modern execution uses machine learning to predict short-term price
movements and optimize execution in real-time. Reinforcement learning
agents learn optimal policies from historical execution data; deep
learning models predict price impact and liquidity.

## 5.5 References

- Almgren & Chriss, "Optimal execution of portfolio transactions",
  *Journal of Risk* 3(2), 2001.
- Almgren & Chriss, "Value under liquidation", *Risk* 14(12), 2001.
- Perold, "The implementation shortfall: paper versus reality",
  *Journal of Portfolio Management* 14(3), 1988.
- Almgren, "Optimal trading with stochastic liquidity and volatility",
  *Applied Mathematical Finance* 10(1), 2003.
- Cartea, Jaimungal, Penalva, *Algorithmic and High-Frequency Trading*,
  Cambridge UP, 2015.
