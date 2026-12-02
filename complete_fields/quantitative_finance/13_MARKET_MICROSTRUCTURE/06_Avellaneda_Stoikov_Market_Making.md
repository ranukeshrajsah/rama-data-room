---
title: "06. The Avellaneda–Stoikov Market-Making Model"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/06_Avellaneda_Stoikov_Market_Making.md
document_type: document
last_reviewed: 2026-11-30
---
# 06. The Avellaneda–Stoikov Market-Making Model

## 6.1 Problem Statement

The Avellaneda–Stoikov (2008) model provides the canonical stochastic-control framework for market making. A market maker posts bid and ask quotes around a reference price, earns the spread on filled volume, and manages **inventory risk** — the risk that accumulated positions move adversely before they can be offloaded.

Setup:

- The **midprice** $S_t$ follows an arithmetic Brownian motion (extended later to include order-flow imbalance alpha):
$$
dS_t = \sigma\, dW_t.
$$
- The market maker chooses symmetric quote offsets $\delta^b, \delta^a \ge 0$ around $S_t$, posting bid $S_t - \delta^b$ and ask $S_t + \delta^a$.
- Buy orders arrive at rate $\lambda(\delta^b)$ and sell orders at rate $\lambda(\delta^a)$, where $\lambda(\delta) = A e^{-k\delta}$ is decreasing in the distance from midprice — traders are more likely to hit quotes closer to the touch.
- Fills occur as Poisson arrivals; each fill changes inventory $q$ by $\pm 1$ unit.
- The market maker maximizes expected terminal utility of wealth:
$$
\max_{\delta^b, \delta^a} \mathbb{E}\left[-e^{-\gamma X_T}\right],
$$
where $X_T$ is terminal cash-plus-inventory mark-to-market and $\gamma > 0$ is absolute risk aversion.

## 6.2 Indifference Reservation Price

Because inventory $q$ is risky, the market maker's reservation (indifference) price differs from midprice. Intuition: a long position ($q > 0$) loses value when $S$ falls, so the market maker shades quotes down — willing to buy cheaper and sell cheaper — to encourage offloading.

Formally, the value function $u(s, x, q, t)$ solves the HJB equation:

$$
\partial_t u + \frac{\sigma^2}{2}\partial_{ss}u + \max_{\delta^b}\lambda^b(\delta^b)\big[u(s, x + s - \delta^b, q-1, t) - u\big] + \max_{\delta^a}\lambda^a(\delta^a)\big[u(s, x + s + \delta^a, q+1, t) - u\big] = 0
$$

with terminal condition $u(s,x,q,T) = -e^{-\gamma(x + q s)}$.

The exponential utility ansatz yields a separation:

$$
u(s, x, q, t) = -e^{-\gamma(x + q s + \theta_q(t))}
$$

where $\theta_q(t)$ captures the inventory-dependent certainty equivalent. Substituting and collecting terms gives a system of ODEs for $\theta_q(t)$; in the asymptotic (infinite-horizon / steady-state) limit, the solution yields closed-form optimal quotes.

## 6.3 Optimal Quotes

The steady-state optimal bid and ask offsets are

$$
\boxed{\;
\delta^{b*} = \frac{1}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right) + \left(\frac{2q+1}{2}\right)\gamma\sigma^2(T-t) + \frac{s - r}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right)
\;}
$$

with an analogous expression for $\delta^{a*}$ where the inventory term changes sign. The practical, widely-implemented version (used in Cartea–Jaimungal–Penalva's textbook treatment) for the reservation price $r(s,q,t)$ and half-spread $\psi$:

$$
r = s - q\,\gamma\sigma^2(T-t), \qquad
\psi = \frac{1}{\gamma}\ln\!\left(1 + \frac{\gamma}{k}\right) + \frac{\gamma\sigma^2(T-t)}{2},
$$

and quotes posted at $r \pm \psi$:

$$
\text{bid} = r - \psi, \qquad \text{ask} = r + \psi.
$$

Interpretation:

- **Reservation price shifts against inventory:** $r = s - q\gamma\sigma^2(T-t)$. Long inventory ($q>0$) pushes $r$ below midprice, making the market maker quote lower on both sides — eager to sell, reluctant to buy.
- **Half-spread has two components:** the first term $\frac{1}{\gamma}\ln(1+\gamma/k)$ is the **adverse-selection / option-value** component (compensation for being picked off by informed flow); the second $\frac{\gamma\sigma^2(T-t)}{2}$ is the **inventory-risk** component, growing with remaining horizon and volatility.
- Higher risk aversion $\gamma$ → wider spreads and stronger inventory aversion; higher fill intensity $k$ → tighter spreads.

### Worked example

Parameters: $S = 100$, $\sigma = 0.02$/√day (2% daily vol), $\gamma = 0.1$, $k = 1.5$ per dollar, $T - t = 1$ day, inventory $q = 0$.

$$
\psi = \frac{1}{0.1}\ln(1 + 0.1/1.5) + \frac{0.1 \cdot 0.0004 \cdot 1}{2}
= 10 \ln(1.0667) + 0.00002
= 10(0.0645) + 0.00002 \approx 0.645.
$$

So half-spread ≈ $0.645 → bid = 99.36, ask = 100.64$ — a very wide spread, indicating that with these parameters ($\sigma$ in dollars per √day = $2 on a $100 stock; note units must be consistent) the model produces conservative quotes. With more realistic per-second $\sigma$ and shorter horizons, spreads narrow to a few cents. With inventory $q = 5$ units, $r = 100 - 5(0.1)(0.0004)(1) = 99.9998$, shifting quotes down ~2bp — small for one day but compounds over holding periods.

## 6.4 Extensions

- **Alpha signals:** Cartea, Jaimungal & Penalva (2015) extend the model to include a short-horizon predictive signal $I_t$ (e.g., order-book imbalance): the reservation price becomes $r = s + \alpha I - q\gamma\sigma^2(T-t)$, tilting quotes toward the predicted direction.
- **Stochastic volatility and jumps:** Guéant, Lehalle & Fernandez-Tapia (2013) derive closed-form approximations; Fodra & Pham (2010) treat general diffusions.
- **Multi-asset market making:** portfolio inventory risk couples quotes across correlated instruments.
- **Latency and adverse selection:** Cartea & Jaimungal (2016) model the option value of waiting vs. executing immediately under latency, relevant for HFT market makers.

## 6.5 Calibration and Practical Implementation

Calibration requires estimating:

1. **$\sigma$:** realized volatility of the midprice at the relevant horizon (per second for HFT, per minute for slower makers).
2. **$A, k$:** fit $\lambda(\delta) = A e^{-k\delta}$ to observed fill rates vs. quote distance — typically estimated from own order-fill data or exchange message data.
3. **$\gamma$:** chosen to match risk limits; effectively a tuning parameter controlling inventory aversion.
4. **$T-t$:** the effective liquidation horizon — for market makers often set to minutes or the expected time to flatten inventory.

In practice, market makers run **multi-factor extensions**: quote skewing by inventory, volatility scaling (widen when $\sigma$ spikes), toxicity filtering (widen or pull quotes when VPIN is high), and exchange-specific rebate optimization.

## 6.6 Limitations

- Brownian midprice ignores jumps, microstructure noise, and discrete ticks.
- The exponential intensity $Ae^{-k\delta}$ is a reduced-form fit; real fill dynamics depend on queue position (Ch. 11) and order-flow toxicity.
- The model assumes the market maker is a price-taker in quote space; strategic interactions with other makers (who also shade) are not modeled.
- Terminal condition assumes flat inventory at $T$; real desks roll positions.

## 6.7 Summary

Avellaneda–Stoikov converts market making into a tractable stochastic control problem: post symmetric quotes around an inventory-adjusted reservation price, with half-spread compensating for adverse selection and inventory risk. It remains the workhorse model for electronic market making, extended in practice by alpha signals, volatility scaling, and toxicity filters. Chapter 9 treats the broader HFT strategy space; Chapter 16 treats optimal execution for the taker side.

## 6.6 Calibration in Practice: A Detailed Guide

### 6.6.1 Estimating the Fill Intensity $\lambda(\delta) = Ae^{-k\delta}$

The exponential intensity is fit to observed fill rates as a function of quote distance from midprice. Data needed: own order submissions with timestamps, fill/cancel outcomes, and contemporaneous midprice. Procedure:

1. For each order, compute $\delta = |\text{quote price} - \text{midprice}|$ at submission.
2. Compute fill indicator within a fixed horizon (e.g., 1 second).
3. Bin by $\delta$; compute fill probability per bin.
4. Fit $\ln(\text{fill rate}) = \ln A - k\delta$ by OLS.

Typical values: $A \approx 1$–$10$ fills/sec at $\delta=0$; $k \approx 50$–$200$ per dollar (fill probability decays fast with distance). For a $100 stock with $k=100$, moving quote 1 cent further reduces fill rate by $e^{-1} \approx 37\%$.

### 6.6.2 Estimating $\sigma$ and $\gamma$

- $\sigma$: realized volatility of midprice at the relevant horizon (per second for HFT). Use 5-minute realized variance scaled to per-second, or GARCH-filtered volatility.
- $\gamma$: risk aversion — not directly estimable; chosen to match inventory limits. Higher $\gamma$ → tighter inventory control, wider spreads. Typical $\gamma \approx 0.01$–$0.1$ for equities.

### 6.6.3 Choosing the Horizon $T-t$

The model assumes flat inventory at $T$. In practice, $T-t$ is the **expected time to flatten inventory** — set to the average holding period (minutes for HFT, hours for slower makers). Shorter $T$ → more aggressive inventory aversion; longer $T$ → closer to myopic quoting.

## 6.7 Multi-Factor Extensions: Alpha, Toxicity, and Rebate

### 6.7.1 Alpha Signal

Cartea, Jaimungal & Penalva (2015) extend AS to include a short-horizon predictive signal $I_t$ (e.g., order-book imbalance):

$$
r = s + \alpha I_t - q\gamma\sigma^2(T-t),
$$

where $\alpha$ is the signal's expected return per unit. When $I_t > 0$ (buy imbalance), reservation price shifts up — the maker quotes higher on both sides, skewing toward selling. This is the **inventory + alpha** reservation price.

### 6.7.2 Toxicity Adjustment

When VPIN or short-term volatility spikes, widen quotes:

$$
\psi_t = \psi_{base} \times (1 + \kappa \cdot \text{VPIN}_t) + \lambda \cdot \hat\lambda_t.
$$

This is the practical implementation of adverse-selection compensation — the model's $\frac{1}{\gamma}\ln(1+\gamma/k)$ term is the *average* adverse selection; toxicity adjustment makes it time-varying.

### 6.7.3 Multi-Venue Quoting

Post quotes on multiple exchanges simultaneously. Each venue has different fee/rebate, queue dynamics, and toxicity. The optimal allocation across venues is a portfolio problem: maximize expected profit subject to inventory constraints across all venues.

## 6.8 The Market Maker's P&L Decomposition

For a market maker running AS quotes, daily P&L decomposes as:

$$
\text{P\&L} = \underbrace{\text{spread capture}}_{\text{half-spread} \times \text{volume}} - \underbrace{\text{adverse selection}}_{\text{post-fill drift}} - \underbrace{\text{inventory cost}}_{\text{mark-to-market on } q} + \underbrace{\text{rebates}}_{\text{maker fees}}.

$$

The AS model optimizes the trade-off: wider spreads capture more per trade but fill less; tighter spreads fill more but earn less per trade and face more adverse selection. The optimal quote equates marginal spread revenue to marginal adverse-selection cost.

### Worked example: P&L attribution

Market maker quotes 100.00 × 100.01, fills 10,000 shares/day each side. Half-spread $0.005$ → spread capture $100. Adverse selection: post-fill midpoint drift $0.002$/share on average → cost $40$. Inventory: average $q = 500$ shares, daily vol $2\%$ → expected inventory P&L variance $(500 \times 2)^2 = 1M$ → std $1,000$; expected cost ~half-spread equivalent ~$20$. Rebates: $10,000 \times 2 \times 0.002 = 40$. Net P&L ~$80/day before infrastructure costs.

## 6.9 Limitations (Extended)

- **Single-asset:** ignores correlation with other positions — multi-asset makers need portfolio models.
- **Exogenous intensity:** assumes fill intensity doesn't depend on own quotes' queue position — in reality, queue position matters (Chapter 12).
- **No strategic interaction:** assumes other makers don't respond — in reality, quote competition is game-theoretic.
- **Brownian midprice:** misses jumps, microstructure noise, discrete ticks.
- **Terminal condition:** flat inventory at $T$ is unrealistic for continuous market making.

## 6.10 Summary (Extended)

Avellaneda-Stoikov provides the stochastic-control foundation for market making: post symmetric quotes around an inventory-adjusted reservation price, with half-spread compensating adverse selection and inventory risk. Practical extensions add alpha signals, toxicity filters, multi-venue allocation, and rebate optimization. Calibration requires fill-intensity estimation, volatility measurement, and risk-aversion tuning. Chapter 9 covers the broader HFT strategy space; Chapter 16 covers execution.

## References

- Avellaneda, M., & Stoikov, S. (2008). High-frequency trading in a limit order book. *Quantitative Finance*, 8(3), 217–224.
- Cartea, Á., Jaimungal, S., & Penalva, J. (2015). *Algorithmic and High-Frequency Trading*. Cambridge University Press.
- Guéant, O., Lehalle, C.-A., & Fernandez-Tapia, J. (2013). Dealing with the inventory risk: a solution to the market making problem. *Mathematics and Financial Economics*, 7, 477–507.
- Fodra, P., & Pham, H. (2010). High frequency trading and asymptotic methods in algorithmic and quantitative trading. *SIAM J. Financial Math.*, 1(1), 712–732.
- Cartea, Á., & Jaimungal, S. (2016). Risk metrics and fine tuning of high frequency trading strategies. *Math. Finance*, 26(4), 814–842.
