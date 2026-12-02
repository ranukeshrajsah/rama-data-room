---
title: "10 — Reinforcement Learning for Market Making and Optimal Execution"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/10_rl_market_making.md
document_type: document
last_reviewed: 2026-11-30
state: "market state $s_t$ — price, volume, order book imbalance, volatility, inventory, time to close."
action: "quote parameters — bid price, ask price, bid size, ask size."
reward: "P&L — spread earned minus inventory cost minus adverse selection cost."
policy: "neural network $\\pi(s_t)$ that maps state to action."
---
# 10 — Reinforcement Learning for Market Making and Optimal Execution

## 10.1 Market Making as a Sequential Decision Problem

**Market making** is the activity of providing liquidity by continuously posting bid and ask quotes. The market maker earns the **bid–ask spread** but faces **inventory risk** — if the price moves against their position, they lose money.

Classical market making models (Avellaneda–Stoikov 2008) formulate the problem as a stochastic control problem: choose the optimal spread and skew as functions of inventory and market state. The solution is an **analytical approximation** — the optimal spread is proportional to inventory, and the optimal skew shifts quotes to reduce inventory.

**Reinforcement learning (RL)** replaces the analytical solution with a learned policy: the market maker observes the market state (price, volume, order book, inventory, time) and learns the optimal action (quote price and size) through trial and error.

## 10.2 The Avellaneda–Stoikov Benchmark

The **Avellaneda–Stoikov model** (2008) is the canonical market-making model:

$$\max_{\delta^a, \delta^b} \mathbb{E}\left[\int_0^T \left(\delta^a_t dN^a_t + \delta^b_t dN^b_t - \frac{\gamma}{2}\sigma^2 q_t^2\right)dt\right],$$

where $\delta^a, \delta^b$ are the ask and bid spreads, $dN^a, dN^b$ are the arrival rates of buy/sell orders, $\gamma$ is risk aversion, $\sigma$ is volatility, and $q_t$ is inventory.

The optimal spread is:

$$\delta^* = \gamma \sigma^2 (T-t) + \frac{2}{\gamma}\ln\left(1 + \frac{\gamma}{2}\right),$$

and the optimal skew is proportional to inventory: the market maker quotes more aggressively to reduce inventory.

**Limitations:**
- Assumes constant volatility and Poisson order arrivals.
- Ignores order book dynamics and adverse selection.
- Analytical solution is an approximation, not exact.

## 10.3 RL for Market Making

### 10.3.1 The RL formulation

**State:** market state $s_t$ — price, volume, order book imbalance, volatility, inventory, time to close.

**Action:** quote parameters — bid price, ask price, bid size, ask size.

**Reward:** P&L — spread earned minus inventory cost minus adverse selection cost.

**Policy:** neural network $\pi(s_t)$ that maps state to action.

### 10.3.2 Training

The RL agent is trained on historical or simulated market data:

1. **Simulate** market dynamics (order arrivals, price movements, fills).
2. **For each step**, observe state, choose action, observe reward.
3. **Update policy** using policy gradient (REINFORCE, PPO, actor-critic) or Q-learning.

### 10.3.3 Advantages over Avellaneda–Stoikov

- **Adaptivity:** learns to adjust quotes based on order book dynamics, volatility regimes, and time of day.
- **Nonlinearity:** captures nonlinear relationships between state and optimal action.
- **Robustness:** can be trained on multiple market regimes to be robust to regime changes.
- **Multi-asset:** can learn to market-make across multiple assets simultaneously.

### 10.3.4 Challenges

- **Adverse selection:** the RL agent must learn to avoid being picked off by informed traders — a key challenge that Avellaneda–Stoikov ignores.
- **Market impact:** large quotes move the market; the RL agent must account for its own impact.
- **Regime changes:** market conditions change; the policy must adapt or be retrained.
- **Interpretability:** the learned policy is a black box; risk managers need explanations.

## 10.4 Optimal Execution with RL

**Optimal execution** is the problem of trading a large order with minimal market impact and cost. Classical models (Almgren–Chriss 2001) assume linear or quadratic market impact and solve for the optimal trading schedule analytically.

**RL for execution:**
- **State:** remaining shares, time elapsed, current price, volume, volatility.
- **Action:** trade size at each step.
- **Reward:** negative of implementation shortfall (execution price vs. arrival price).

RL learns to **adapt to market conditions** — trade more when volume is high, less when volatility is high, and accelerate near the deadline.

## 10.5 Deep Hedging vs. RL Market Making

**Deep hedging** (file 03) is RL applied to hedging a derivative — the state is the option's moneyness, time to expiry, and underlying price; the action is the hedge ratio.

**RL market making** is RL applied to quoting — the state is the order book and inventory; the action is the quote.

Both use the same RL machinery but differ in the problem structure: hedging is a **replication problem** (match a payoff), market making is a **control problem** (maximize P&L under constraints).

## 10.6 Practical Implementation

### 10.6.1 Data requirements

- **High-frequency data:** tick-by-tick order book, trades, quotes.
- **Historical simulations:** replay historical data to train the RL agent.
- **Live simulation:** paper trading on live data before deploying.

### 10.6.2 Model architecture

- **State encoder:** process order book, trades, and features into a state vector.
- **Policy network:** map state to action (e.g., Gaussian policy for continuous actions).
- **Value network:** estimate expected return for actor-critic methods.

### 10.6.3 Risk management

- **Position limits:** cap inventory to limit risk.
- **Loss limits:** stop trading if losses exceed threshold.
- **Model validation:** backtest on out-of-sample data; stress test on extreme scenarios.

## 10.7 References

- Avellaneda, M. and Stoikov, S. (2008), "High-Frequency Trading in a Limit Order Book," *Quantitative Finance* 8(3).
- Spooner, T. et al. (2018), "Market Making via Reinforcement Learning," *Proc. ICAIF*.
- Ganesh, S. et al. (2019), "Reinforcement Learning for Market Making in a Multi-agent Dealer Market," *Proc. ACM ICAIF*.
- Kolm, P. N. and Ritter, G. (2019), "Dynamic Replication and Hedging: A Reinforcement Learning Approach," *J. Financial Data Science*.
- Moody, J. and Saffell, M. (2001), "Learning to Trade via Direct Reinforcement," *IEEE Trans. Neural Networks* 12(4).
- Buehler, H. et al. (2019), "Deep Hedging," *Quantitative Finance* 19(8).
