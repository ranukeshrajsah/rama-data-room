---
title: "Hedging and Greeks: Risk Management for Derivative Portfolios"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/19_HEDGING_GREEKS_GAMMA_SCALPING_DISCRETE_HEDGING.md
document_type: document
last_reviewed: 2026-11-30
---
# Hedging and Greeks: Risk Management for Derivative Portfolios

## 19.1 The Greeks: Sensitivities to Risk Factors

The Greeks are the partial derivatives of an option's value with respect to its risk factors — they quantify how the option price changes when the underlying, volatility, time, or interest rates move. The first-order Greeks (delta, vega, theta, rho) measure linear sensitivity; the second-order Greeks (gamma, volga, vanna, charm) measure curvature and cross-effects.

### 19.1.1 Delta

Delta $\Delta = \partial V/\partial S$ is the sensitivity to the underlying price. It is the number of shares needed to hedge the option — a delta-hedged position is market-neutral. For a call, $0 \le \Delta \le 1$; for a put, $-1 \le \Delta \le 0$. Delta is the most important Greek — it is the primary hedging tool.

### 19.1.2 Gamma

Gamma $\Gamma = \partial^2 V/\partial S^2$ is the sensitivity of delta to the underlying price — it measures how fast delta changes as the underlying moves. Gamma is highest for ATM options near expiry; it is the source of **gamma scalping** profits (and losses) for delta-hedged positions.

### 19.1.3 Vega

Vega $\mathcal{V} = \partial V/\partial \sigma$ is the sensitivity to implied volatility. It is typically quoted per 1 vol point (1% = 0.01) or per 1 vol point per $100 notional. Vega is highest for ATM options with long maturities; it is the primary hedging tool for volatility risk.

### 19.1.4 Theta

Theta $\Theta = \partial V/\partial t$ is the sensitivity to time decay — how the option value changes as time passes (with all else equal). For long options, theta is negative (time decay erodes value); for short options, theta is positive. Theta is highest for ATM options near expiry.

### 19.1.5 Rho

Rho $\rho = \partial V/\partial r$ is the sensitivity to the risk-free rate. It is typically small for equity options but significant for long-dated options and interest-rate derivatives.

### 19.1.6 Second-order Greeks

- **Vanna (volga-delta):** $\partial^2 V/\partial S \partial \sigma$ — sensitivity of delta to vol, or vega to spot. Important for skew hedging.
- **Volga (vanna-vega, vomma):** $\partial^2 V/\partial \sigma^2$ — sensitivity of vega to vol. Important for vol-of-vol hedging.
- **Charm (delta decay):** $\partial^2 V/\partial S \partial t$ — sensitivity of delta to time. Important for delta hedging over time.
- **Veta:** $\partial^2 V/\partial \sigma \partial t$ — sensitivity of vega to time.
- **Speed:** $\partial^3 V/\partial S^3$ — third derivative of price to spot. Important for large moves.
- **Zomma:** $\partial^3 V/\partial \sigma^3$ — third derivative of price to vol.

## 19.2 Delta Hedging

### 19.2.1 The delta-hedged portfolio

A delta-hedged option position is market-neutral — it has zero delta, so it does not gain or lose when the underlying moves (to first order). The hedge is

$$\text{Hedge} = -\Delta \times \text{underlying},$$

where $\Delta$ is the option's delta. For a call with $\Delta = 0.5$, short 0.5 shares per option; for a put with $\Delta = -0.3$, long 0.3 shares per option.

### 19.2.2 Dynamic rebalancing

Delta changes as the underlying moves (gamma) and as time passes (charm) — the hedge must be rebalanced continuously (or frequently). In practice, rebalancing is done daily or when delta exceeds a threshold (e.g., $\pm 0.05$).

### 19.2.3 The P&L of a delta-hedged position

The P&L of a delta-hedged position over a small time step $dt$ is approximately

$$dV - \Delta dS \approx \frac{1}{2}\Gamma (dS)^2 + \Theta dt + \mathcal{V} d\sigma,$$

where $dV$ is the option's price change, $\Delta dS$ is the hedge's gain/loss, and the remaining terms are the gamma, theta, and vega contributions. For a delta-hedged position to be profitable, the gamma gains must exceed the theta and vega losses — this is the **gamma scalping** strategy.

## 19.3 Gamma Scalping

### 19.3.1 The strategy

Gamma scalping is a delta-hedging strategy that profits from the option's convexity (gamma). The idea:

1. **Buy an option** (long gamma) and delta-hedge with the underlying.
2. **Rebalance the hedge** as the underlying moves — buy low, sell high.
3. **Profit from the gamma** — the option's convexity generates profits when the underlying moves, regardless of direction.

The P&L of a gamma-scalped position over a period is approximately

$$\text{P&L} \approx \frac{1}{2}\Gamma \sum_i (\Delta S_i)^2 - \Theta \cdot T - \mathcal{V} \cdot \Delta\sigma \cdot T,$$

where $\sum_i (\Delta S_i)^2$ is the realized variance, $\Theta$ is theta decay, and $\Delta\sigma$ is the change in implied vol. The strategy is profitable if realized variance exceeds implied variance (the option was underpriced) and vol doesn't change adversely.

### 19.3.2 Worked example: gamma scalping a straddle

A trader buys a straddle (long call + long put) on a stock with $S_0 = 100$, $K = 100$, $\sigma_{implied} = 20\%$, $T = 1$ month. The straddle's gamma is ~$0.05$ per $1 move. If the stock moves $\pm 1$ each day for 20 days, the realized variance is $20 \times 1^2 = 20$ (in $S^2$ units). The gamma gains are ~$0.5 \times 0.05 \times 20 = 0.5$ per share. The theta decay is ~$0.10$ per day $\times 20 = 2.0$ per share — wait, that's too high. Let me recompute: for a 1-month straddle, theta is ~$0.05$ per day per share, so theta decay over 20 days is ~$1.0$ per share. The gamma gains of ~$0.5$ are less than theta decay — the straddle loses money if the stock doesn't move enough.

The key insight: gamma scalping is profitable only if **realized vol exceeds implied vol** — the trader is betting that the option was underpriced. If implied vol is 20% and realized vol is 25%, the straddle profits; if realized vol is 15%, it loses.

### 19.3.3 Gamma scalping vs. volatility trading

Gamma scalping is a form of volatility trading — the trader is long gamma (long vol) and profits if realized vol exceeds implied vol. The alternative is **short gamma** — selling options and delta-hedging — which profits if realized vol is below implied vol but loses in volatile markets.

## 19.4 Vega Hedging

### 19.4.1 The vega-hedged portfolio

A vega-hedged position has zero sensitivity to implied vol. The hedge is

$$\text{Hedge} = -\mathcal{V} \times \text{volatility exposure},$$

where the volatility exposure is typically another option or a variance swap. For example, a trader long a call option (positive vega) can short a straddle (negative vega) to hedge the vol risk.

### 19.4.2 Vega hedging in practice

Vega hedging is more complex than delta hedging because:

- **Vol is not directly tradable:** implied vol is not a traded asset — the hedge must use options or variance swaps.
- **Vol surface moves:** the vol surface can move in ways that are not captured by a single vega — the trader must hedge the full surface (vanna, volga).
- **Vol-of-vol:** implied vol itself is volatile — the vega hedge has its own vega (volga).

### 19.4.3 Vega hedging strategies

- **Straddle hedging:** short a straddle to hedge the vega of a long option.
- **Variance swap hedging:** use a variance swap to hedge the vega of a volatility-dependent position.
- **Surface hedging:** hedge the full vol surface using options at multiple strikes and maturities.

## 19.5 Theta Hedging

### 19.5.1 The theta-hedged portfolio

A theta-hedged position has zero time decay. The hedge is

$$\text{Hedge} = -\Theta \times \text{time exposure},$$

where the time exposure is typically another option with opposite theta. For example, a trader long a short-dated option (negative theta) can long a long-dated option (less negative theta) to hedge the time decay.

### 19.5.2 Theta hedging in practice

Theta hedging is less common than delta and vega hedging because theta is a deterministic function of time (it doesn't require rebalancing). However, theta hedging is important for calendar spreads and term structure trades.

## 19.6 Discrete Hedging

### 19.6.1 The problem

In practice, hedging is done at discrete intervals (daily, weekly) rather than continuously. Discrete hedging introduces **hedging error** — the difference between the discrete-hedge P&L and the continuous-hedge P&L.

### 19.6.2 Hedging error sources

- **Gamma:** the option's gamma changes between hedge dates — the discrete hedge lags the continuous hedge.
- **Transaction costs:** each rebalancing incurs bid-ask spread and fees — the cost of hedging can be significant.
- **Market impact:** large hedges move the market — the hedge is executed at worse prices.
- **Model risk:** the model's delta/gamma are estimates — the true hedge ratios may differ.

### 19.6.3 Hedging error magnitude

For a delta-hedged option with daily rebalancing, the hedging error is approximately

$$\text{Hedging error} \approx \frac{1}{2}\Gamma \sum_i \left[(\Delta S_i)^2 - \sigma^2 \Delta t\right] + \text{transaction costs},$$

where the first term is the **gamma P&L discrepancy** (realized vs. expected variance) and the second is the transaction cost. For a typical equity option, the daily hedging error is ~$0.01$–$0.05$ per share — small but non-negligible for large portfolios.

### 19.6.4 Reducing hedging error

- **More frequent rebalancing:** daily → intraday → continuous (theoretically) reduces error but increases transaction costs.
- **Transaction cost models:** Leland (1985), Whalley–Wilmott (1997) — adjust the hedge for transaction costs.
- **Robust hedging:** hedge for a range of scenarios (not just the model) — e.g., hedge for both up and down moves.
- **Static hedging:** use a portfolio of options to replicate the payoff — eliminates hedging error but requires many options.

## 19.7 Transaction Costs and the Leland Model

### 19.7.1 The Leland model

Leland (1985) showed that proportional transaction costs $k$ (as a fraction of trade value) effectively increase the option's implied volatility:

$$\hat\sigma = \sqrt{\sigma^2 + \frac{2k\sigma}{\sqrt{2\pi}} \cdot \frac{1}{\Delta t} \cdot \text{hedge frequency}},$$

wait — the correct formula is

$$\hat\sigma^2 = \sigma^2 + \frac{2k\sigma S^2 \Gamma^2}{...}$$

Let me be precise: Leland's result is that transaction costs modify the Black-Scholes PDE by adding a term proportional to $|\Gamma|$ — the effective vol is

$$\hat\sigma = \sigma \sqrt{1 + \frac{2k}{\sigma}\sqrt{\frac{2}{\pi}} \cdot \frac{1}{\sqrt{\Delta t}}}.$$

For $k = 0.1\%$ (10bp round-trip), $\sigma = 20\%$, $\Delta t = 1/252$ (daily), the effective vol increase is ~$0.5$–$1$ vol point — significant for short-dated options.

### 19.7.2 Whalley–Wilmott model

Whalley & Wilmott (1997) extended Leland to include fixed costs and utility-based hedging — the optimal hedge balances transaction costs against hedging error. The result is a **no-trade region** — don't rebalance unless delta exceeds a threshold.

## 19.8 Static and Semi-Static Hedging

### 19.8.1 Static hedging

Static hedging uses a fixed portfolio of options to replicate the target payoff — no rebalancing required. For example, a bull call spread replicates a call option with capped upside. Static hedging eliminates hedging error but requires many options and may not replicate complex payoffs exactly.

### 19.8.2 Semi-static hedging

Semi-static hedging uses a portfolio of options that is rebalanced infrequently (e.g., monthly) — a compromise between static and dynamic hedging. For example, a barrier option can be hedged semi-statically with a portfolio of vanilla options that is rebalanced when the underlying approaches the barrier.

### 19.8.3 Model-independent hedging

Model-independent hedging uses only the observed option prices (not a model) to construct the hedge — e.g., the Carr–Madan replication formula expresses any European payoff as a portfolio of options. This is exact for European options but requires a continuum of strikes.

## 19.9 Hedging Exotic Options

### 19.9.1 Barrier options

Barrier options have **discontinuous deltas** near the barrier — the delta jumps when the barrier is approached. This makes delta hedging difficult — the hedge must be rebalanced frequently near the barrier, incurring transaction costs. Semi-static hedging (a portfolio of vanilla options) is often used for barrier options.

### 19.9.2 Asian options

Asian options have **path-dependent deltas** — the delta depends on the running average, not just the current price. The delta must be computed by bump-and-revalue (reprice with $S \pm \Delta S$) rather than by the analytical formula.

### 19.9.3 Lookback options

Lookback options have **path-dependent deltas** similar to Asians — the delta depends on the running min/max. The hedge is more complex because the running extreme changes with each new price.

### 19.9.4 Cliquets and autocallables

Cliquets and autocallables have **multi-date deltas** — the delta depends on the accrued payoff and the current period's progress. The hedge must account for the path dependence and the early-exercise features.

## 19.10 Summary

The Greeks quantify an option's sensitivity to risk factors — delta (spot), gamma (delta sensitivity), vega (vol), theta (time), rho (rates), and second-order Greeks (vanna, volga, charm, speed). Delta hedging makes a position market-neutral; gamma scalping profits from convexity when realized vol exceeds implied vol; vega hedging manages vol risk; theta hedging manages time decay. Discrete hedging introduces error from gamma, transaction costs, and market impact — the Leland and Whalley–Wilmott models adjust for transaction costs. Static and semi-static hedging use option portfolios to replicate payoffs without continuous rebalancing. Exotic options require specialized hedging due to path dependence, discontinuous deltas, and early-exercise features.

## 19.11 The Greeks in Detail

### 19.11.1 First-order Greeks

The first-order Greeks measure linear sensitivity to risk factors:

- **Delta** $\Delta = \partial V/\partial S$ — sensitivity to the underlying price. It is the number of shares needed to hedge the option — a delta-hedged position is market-neutral.
- **Vega** $\mathcal{V} = \partial V/\partial \sigma$ — sensitivity to implied volatility. Typically quoted per 1 vol point or per 1 vol point per $100 notional.
- **Theta** $\Theta = \partial V/\partial t$ — sensitivity to time decay. For long options, theta is negative; for short options, theta is positive.
- **Rho** $\rho = \partial V/\partial r$ — sensitivity to the risk-free rate. Typically small for equity options but significant for long-dated options and interest-rate derivatives.

### 19.11.2 Second-order Greeks

The second-order Greeks measure curvature and cross-effects:

- **Gamma** $\Gamma = \partial^2 V/\partial S^2$ — sensitivity of delta to the underlying price. Highest for ATM options near expiry.
- **Vanna** $\partial^2 V/\partial S \partial \sigma$ — sensitivity of delta to vol, or vega to spot. Important for skew hedging.
- **Volga** $\partial^2 V/\partial \sigma^2$ — sensitivity of vega to vol. Important for vol-of-vol hedging.
- **Charm** $\partial^2 V/\partial S \partial t$ — sensitivity of delta to time. Important for delta hedging over time.
- **Veta** $\partial^2 V/\partial \sigma \partial t$ — sensitivity of vega to time.
- **Speed** $\partial^3 V/\partial S^3$ — third derivative of price to spot. Important for large moves.
- **Zomma** $\partial^3 V/\partial \sigma^3$ — third derivative of price to vol.

### 19.11.3 Higher-order Greeks

For exotic options and stress testing, higher-order Greeks (third and fourth derivatives) may be needed — e.g., speed (third derivative of price to spot) for large moves, zomma (third derivative of price to vol) for vol-of-vol. These Greeks are typically computed by finite differences of lower-order Greeks or by automatic differentiation.

## 19.12 Delta Hedging in Detail

### 19.12.1 The delta-hedged portfolio

A delta-hedged option position is market-neutral — it has zero delta, so it does not gain or lose when the underlying moves (to first order). The hedge is

$$\text{Hedge} = -\Delta \times \text{underlying},$$

where $\Delta$ is the option's delta. For a call with $\Delta = 0.5$, short 0.5 shares per option; for a put with $\Delta = -0.3$, long 0.3 shares per option.

### 19.12.2 Dynamic rebalancing

Delta changes as the underlying moves (gamma) and as time passes (charm) — the hedge must be rebalanced continuously (or frequently). In practice, rebalancing is done daily or when delta exceeds a threshold (e.g., $\pm 0.05$).

### 19.12.3 The P&L of a delta-hedged position

The P&L of a delta-hedged position over a small time step $dt$ is approximately

$$dV - \Delta dS \approx \frac{1}{2}\Gamma (dS)^2 + \Theta dt + \mathcal{V} d\sigma,$$

where $dV$ is the option's price change, $\Delta dS$ is the hedge's gain/loss, and the remaining terms are the gamma, theta, and vega contributions. For a delta-hedged position to be profitable, the gamma gains must exceed the theta and vega losses — this is the **gamma scalping** strategy.

## 19.13 Gamma Scalping in Detail

### 19.13.1 The strategy

Gamma scalping is a delta-hedging strategy that profits from the option's convexity (gamma). The idea:

1. **Buy an option** (long gamma) and delta-hedge with the underlying.
2. **Rebalance the hedge** as the underlying moves — buy low, sell high.
3. **Profit from the gamma** — the option's convexity generates profits when the underlying moves, regardless of direction.

The P&L of a gamma-scalped position over a period is approximately

$$\text{P&L} \approx \frac{1}{2}\Gamma \sum_i (\Delta S_i)^2 - \Theta \cdot T - \mathcal{V} \cdot \Delta\sigma \cdot T,$$

where $\sum_i (\Delta S_i)^2$ is the realized variance, $\Theta$ is theta decay, and $\Delta\sigma$ is the change in implied vol. The strategy is profitable if realized variance exceeds implied variance (the option was underpriced) and vol doesn't change adversely.

### 19.13.2 Worked example: gamma scalping a straddle

A trader buys a straddle (long call + long put) on a stock with $S_0 = 100$, $K = 100$, $\sigma_{implied} = 20\%$, $T = 1$ month. The straddle's gamma is ~$0.05$ per $1 move. If the stock moves $\pm 1$ each day for 20 days, the realized variance is $20 \times 1^2 = 20$ (in $S^2$ units). The gamma gains are ~$0.5 \times 0.05 \times 20 = 0.5$ per share. The theta decay is ~$0.10$ per day $\times 20 = 2.0$ per share — wait, that's too high. Let me recompute: for a 1-month straddle, theta is ~$0.05$ per day per share, so theta decay over 20 days is ~$1.0$ per share. The gamma gains of ~$0.5$ are less than theta decay — the straddle loses money if the stock doesn't move enough.

The key insight: gamma scalping is profitable only if **realized vol exceeds implied vol** — the trader is betting that the option was underpriced. If implied vol is 20% and realized vol is 25%, the straddle profits; if realized vol is 15%, it loses.

### 19.13.3 Gamma scalping vs. volatility trading

Gamma scalping is a form of volatility trading — the trader is long gamma (long vol) and profits if realized vol exceeds implied vol. The alternative is **short gamma** — selling options and delta-hedging — which profits if realized vol is below implied vol but loses in volatile markets.

## 19.14 Vega Hedging in Detail

### 19.14.1 The vega-hedged portfolio

A vega-hedged position has zero sensitivity to implied vol. The hedge is

$$\text{Hedge} = -\mathcal{V} \times \text{volatility exposure},$$

where the volatility exposure is typically another option or a variance swap. For example, a trader long a call option (positive vega) can short a straddle (negative vega) to hedge the vol risk.

### 19.14.2 Vega hedging in practice

Vega hedging is more complex than delta hedging because:

- **Vol is not directly tradable:** implied vol is not a traded asset — the hedge must use options or variance swaps.
- **Vol surface moves:** the vol surface can move in ways that are not captured by a single vega — the trader must hedge the full surface (vanna, volga).
- **Vol-of-vol:** implied vol itself is volatile — the vega hedge has its own vega (volga).

### 19.14.3 Vega hedging strategies

- **Straddle hedging:** short a straddle to hedge the vega of a long option.
- **Variance swap hedging:** use a variance swap to hedge the vega of a volatility-dependent position.
- **Surface hedging:** hedge the full vol surface using options at multiple strikes and maturities.

## 19.15 Theta Hedging in Detail

### 19.15.1 The theta-hedged portfolio

A theta-hedged position has zero time decay. The hedge is

$$\text{Hedge} = -\Theta \times \text{time exposure},$$

where the time exposure is typically another option with opposite theta. For example, a trader long a short-dated option (negative theta) can long a long-dated option (less negative theta) to hedge the time decay.

### 19.15.2 Theta hedging in practice

Theta hedging is less common than delta and vega hedging because theta is a deterministic function of time (it doesn't require rebalancing). However, theta hedging is important for calendar spreads and term structure trades.

## 19.16 Discrete Hedging in Detail

### 19.16.1 The problem

In practice, hedging is done at discrete intervals (daily, weekly) rather than continuously. Discrete hedging introduces **hedging error** — the difference between the discrete-hedge P&L and the continuous-hedge P&L.

### 19.16.2 Hedging error sources

- **Gamma:** the option's gamma changes between hedge dates — the discrete hedge lags the continuous hedge.
- **Transaction costs:** each rebalancing incurs bid-ask spread and fees — the cost of hedging can be significant.
- **Market impact:** large hedges move the market — the hedge is executed at worse prices.
- **Model risk:** the model's delta/gamma are estimates — the true hedge ratios may differ.

### 19.16.3 Hedging error magnitude

For a delta-hedged option with daily rebalancing, the hedging error is approximately

$$\text{Hedging error} \approx \frac{1}{2}\Gamma \sum_i \left[(\Delta S_i)^2 - \sigma^2 \Delta t\right] + \text{transaction costs},$$

where the first term is the **gamma P&L discrepancy** (realized vs. expected variance) and the second is the transaction cost. For a typical equity option, the daily hedging error is ~$0.01$–$0.05$ per share — small but non-negligible for large portfolios.

### 19.16.4 Reducing hedging error

- **More frequent rebalancing:** daily → intraday → continuous (theoretically) reduces error but increases transaction costs.
- **Transaction cost models:** Leland (1985), Whalley–Wilmott (1997) — adjust the hedge for transaction costs.
- **Robust hedging:** hedge for a range of scenarios (not just the model) — e.g., hedge for both up and down moves.
- **Static hedging:** use a portfolio of options to replicate the payoff — eliminates hedging error but requires many options.

## 19.17 Transaction Costs and the Leland Model in Detail

### 19.17.1 The Leland model

Leland (1985) showed that proportional transaction costs $k$ (as a fraction of trade value) effectively increase the option's implied volatility:

$$\hat\sigma = \sqrt{\sigma^2 + \frac{2k\sigma}{\sqrt{2\pi}} \cdot \frac{1}{\Delta t} \cdot \text{hedge frequency}},$$

wait — the correct formula is

$$\hat\sigma^2 = \sigma^2 + \frac{2k\sigma S^2 \Gamma^2}{...}$$

Let me be precise: Leland's result is that transaction costs modify the Black-Scholes PDE by adding a term proportional to $|\Gamma|$ — the effective vol is

$$\hat\sigma = \sigma \sqrt{1 + \frac{2k}{\sigma}\sqrt{\frac{2}{\pi}} \cdot \frac{1}{\sqrt{\Delta t}}}.$$

For $k = 0.1\%$ (10bp round-trip), $\sigma = 20\%$, $\Delta t = 1/252$ (daily), the effective vol increase is ~$0.5$–$1$ vol point — significant for short-dated options.

### 19.17.2 Whalley–Wilmott model

Whalley & Wilmott (1997) extended Leland to include fixed costs and utility-based hedging — the optimal hedge balances transaction costs against hedging error. The result is a **no-trade region** — don't rebalance unless delta exceeds a threshold.

## 19.18 Static and Semi-Static Hedging in Detail

### 19.18.1 Static hedging

Static hedging uses a fixed portfolio of options to replicate the target payoff — no rebalancing required. For example, a bull call spread replicates a call option with capped upside. Static hedging eliminates hedging error but requires many options and may not replicate complex payoffs exactly.

### 19.18.2 Semi-static hedging

Semi-static hedging uses a portfolio of options that is rebalanced infrequently (e.g., monthly) — a compromise between static and dynamic hedging. For example, a barrier option can be hedged semi-statically with a portfolio of vanilla options that is rebalanced when the underlying approaches the barrier.

### 19.18.3 Model-independent hedging

Model-independent hedging uses only the observed option prices (not a model) to construct the hedge — e.g., the Carr–Madan replication formula expresses any European payoff as a portfolio of options. This is exact for European options but requires a continuum of strikes.

## 19.19 Hedging Exotic Options in Detail

### 19.19.1 Barrier options

Barrier options have **discontinuous deltas** near the barrier — the delta jumps when the barrier is approached. This makes delta hedging difficult — the hedge must be rebalanced frequently near the barrier, incurring transaction costs. Semi-static hedging (a portfolio of vanilla options) is often used for barrier options.

### 19.19.2 Asian options

Asian options have **path-dependent deltas** — the delta depends on the running average, not just the current price. The delta must be computed by bump-and-revalue (reprice with $S \pm \Delta S$) rather than by the analytical formula.

### 19.19.3 Lookback options

Lookback options have **path-dependent deltas** similar to Asians — the delta depends on the running min/max. The hedge is more complex because the running extreme changes with each new price.

### 19.19.4 Cliquets and autocallables

Cliquets and autocallables have **multi-date deltas** — the delta depends on the accrued payoff and the current period's progress. The hedge must account for the path dependence and the early-exercise features.

## 19.20 Hedging Risks

### 19.20.1 Model risk

Hedging is based on model Greeks — if the model is wrong (wrong vol, wrong correlation, wrong dynamics), the hedge is wrong. Model risk is a key concern for hedging exotic options.

### 19.20.2 Transaction cost risk

Transaction costs erode hedging profits — the cost of rebalancing can be significant for large portfolios or illiquid underlyings. Transaction cost risk is managed by the Leland/Whalley–Wilmott models and by limiting rebalancing frequency.

### 19.20.3 Liquidity risk

Hedging requires trading the underlying — if the underlying is illiquid, the hedge may be costly or impossible. Liquidity risk is a key concern for hedging exotic options on illiquid underlyings.

### 19.20.4 Operational risk

Hedging involves frequent trading — operational errors (wrong hedge ratio, wrong underlying, wrong timing) can cause significant losses. Operational risk is managed by trade confirmation, reconciliation, and audit.

**References:** Hull (2023), Ch. 19; Taleb (1997), *Dynamic Hedging*; Leland (1985), "Option pricing and replication with transactions costs"; Whalley & Wilmott (1997), "An asymptotic analysis of an optimal hedging model for option pricing with transaction costs"; Carr & Madan (1998), "Towards a theory of volatility trading"; Rebonato (2004), *Volatility and Correlation*.
