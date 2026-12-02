---
title: "03 — Deep Hedging and Deep Learning for Derivatives"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/03_deep_hedging.md
document_type: document
last_reviewed: 2026-11-30
setup: "European call, $S_0 = 100$, $K = 100$, $T = 1$, $r = 0$, $\\sigma = 0.2$. Transaction cost $c = 0.001$ per unit of underlying traded."
baseline: "Black–Scholes delta hedge with daily rebalancing. Expected hedging error ~$0.5–1.0$ per option (due to discrete rebalancing and transaction costs)."
deep_hedge: "train a 2-layer LSTM or feedforward network on GBM paths with $n = 52$ weekly rebalancing dates. Objective: minimize CVaR at $\\alpha = 0.95$ of the hedging P&L."
---
# 03 — Deep Hedging and Deep Learning for Derivatives

## 3.1 From Delta Hedging to Deep Hedging

Classical derivatives hedging relies on **delta hedging**: compute the model-implied delta $\Delta = \partial V/\partial S$ and hold that amount of the underlying. This works only under the model's assumptions — lognormal prices, continuous trading, no transaction costs, no jumps. In reality:

- **Transaction costs** make continuous rebalancing impossible.
- **Jumps and volatility clustering** violate diffusion assumptions.
- **Discrete rebalancing** introduces hedging error.
- **Model misspecification** means the delta is wrong.

**Deep hedging** (Buehler et al. 2019, *Quantitative Finance*) replaces the analytical delta with a **neural network policy** trained to minimize a hedging objective under realistic market conditions — simulated or historical paths, transaction costs, discrete rebalancing, and model uncertainty.


## 3.2 The Deep Hedging Framework

### 3.2.1 Setup

Consider a contingent claim with payoff $H$ at maturity $T$ (e.g., a European call). The trader hedges by trading the underlying $S$ and possibly other instruments. At each time step $t_i$, the trader observes the state $X_{t_i}$ (price, volatility, etc.) and chooses a hedge $h_{t_i}$ (amount of underlying to hold). The hedge is rebalanced at discrete times $t_0 < t_1 < \cdots < t_n = T$.

The **hedging P&L** is:

$$\text{P\&L} = H - V_{t_0} + \sum_{i=0}^{n-1} h_{t_i} (S_{t_{i+1}} - S_{t_i}) - \text{transaction costs},$$

where $V_{t_0}$ is the initial price (or the premium received). The goal is to choose the policy $h_{t_i} = \pi(X_{t_i})$ to minimize a risk measure of the P&L — typically a convex risk measure like **expected shortfall (CVaR)** or variance.

### 3.2.2 The optimization problem

The deep hedging problem is:

$$\min_{\pi \in \Pi} \rho\left(\text{P\&L}(\pi)\right),$$

where $\rho$ is a convex risk measure and $\Pi$ is the class of policies (neural networks). The initial price $V_{t_0}$ is chosen so that $\rho(\text{P\&L}) = 0$ — the **indifference price** under the chosen risk measure.

For **CVaR at level $\alpha$**:

$$\rho_\alpha(X) = \mathbb{E}[X | X > \text{VaR}_\alpha(X)] = \min_{\zeta} \left(\zeta + \frac{1}{1-\alpha}\mathbb{E}[(X-\zeta)^+]\right).$$

This is the **Rockafellar–Uryasev** formulation — differentiable, so it can be optimized by backpropagation.

### 3.2.3 Training

The neural network is trained on simulated or historical paths:

1. **Simulate** $N$ paths of the underlying under a chosen model (GBM, Heston, rough Bergomi, or historical bootstrap).
2. **For each path**, compute the P&L under the current hedge policy.
3. **Compute the risk measure** (CVaR, variance, or expected utility).
4. **Backpropagate** the gradient through the network and the path simulation.
5. **Iterate** until convergence.

The key insight: the neural network learns a **hedging strategy that is robust to model misspecification** because it is trained on a distribution of paths, not a single model.

## 3.3 Worked Example: Deep Hedging a European Call

**Setup:** European call, $S_0 = 100$, $K = 100$, $T = 1$, $r = 0$, $\sigma = 0.2$. Transaction cost $c = 0.001$ per unit of underlying traded.

**Baseline:** Black–Scholes delta hedge with daily rebalancing. Expected hedging error ~$0.5–1.0$ per option (due to discrete rebalancing and transaction costs).

**Deep hedge:** train a 2-layer LSTM or feedforward network on GBM paths with $n = 52$ weekly rebalancing dates. Objective: minimize CVaR at $\alpha = 0.95$ of the hedging P&L.

**Results (Buehler et al. 2019):**
- Deep hedge CVaR ~$0.3$ per option — **better than delta hedge** under transaction costs.
- The learned policy is **not delta-like**: it holds less delta when transaction costs are high, more when volatility is high.
- Under model misspecification (train on GBM, test on Heston with jumps), deep hedge **outperforms** delta hedge.

## 3.4 Deep Hedging for Exotic and Path-Dependent Claims

Deep hedging is most valuable for claims where no closed-form delta exists:

- **Barriers and lookbacks:** the payoff depends on the path; delta is path-dependent.
- **Asian options:** average price over the life; delta depends on the running average.
- **Bermudan options:** early exercise; delta depends on the exercise boundary.
- **Callable/puttable bonds:** issuer/holder options.

For these, the deep hedge network learns the **optimal exercise and hedging strategy jointly** — a problem that is intractable analytically but straightforward for reinforcement learning.

## 3.5 Deep Hedging and Reinforcement Learning

Deep hedging is a special case of **reinforcement learning (RL)**:

- **State:** current market state $X_{t_i}$ (price, vol, time to maturity, running average, etc.).
- **Action:** hedge $h_{t_i}$.
- **Reward:** negative of the risk measure of the remaining P&L.
- **Policy:** neural network $\pi(X_{t_i})$.

**Policy gradient methods** (REINFORCE, PPO, actor-critic) are used. The **deep hedging** formulation is more stable than generic RL because the objective is a convex risk measure, not a return.

## 3.6 Model Uncertainty and Robust Hedging

Deep hedging can be extended to **robust hedging** under model uncertainty:

$$\min_{\pi} \max_{\mathbb{Q} \in \mathcal{Q}} \rho_\mathbb{Q}(\text{P\&L}(\pi)),$$

where $\mathcal{Q}$ is a set of plausible models (e.g., all Heston parameters within a range). This is a **distributionally robust optimization** problem — the hedge is optimized for the worst-case model.

**Application:** hedging under volatility uncertainty — the network learns a hedge that works whether vol is 15% or 25%, at the cost of slightly higher expected cost.

## 3.7 Limitations and Practical Issues

1. **Data requirements:** need many paths for training; historical data may not cover rare events.
2. **Overfitting:** the network may overfit the training paths; use walk-forward validation.
3. **Interpretability:** the learned policy is a black box; regulators and risk managers need explanations.
4. **Computational cost:** training is expensive; inference is fast but still slower than analytical delta.
5. **Regulatory:** model risk management requires validation; deep hedging models need extensive backtesting.

## 3.8 References

- Buehler, H. et al. (2019), "Deep Hedging," *Quantitative Finance* 19(8).
- Buehler, H. et al. (2021), "Deep Hedging: Learning to Remove the Drift under Trading Costs," *NeurIPS*.
- Henderson, S. G. et al. (2017), "Deep Hedging of Options Using Reinforcement Learning," *J. Computational Finance*.
- Kolm, P. N. and Ritter, G. (2019), "Dynamic Replication and Hedging: A Reinforcement Learning Approach," *Journal of Financial Data Science*.
- Cao, J. et al. (2021), "Deep Hedging of Derivatives Using Neural Networks," *Operations Research*.
- Rockafellar, R. T. and Uryasev, S. (2000), "Optimization of Conditional Value-at-Risk," *Journal of Risk* 2(3).
- Föllmer, H. and Leukert, P. (1999), "Quantile Hedging," *Finance and Stochastics* 3(3).
