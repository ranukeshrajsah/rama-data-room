---
title: "Volatility Derivatives: Variance Swaps, Volatility Swaps, VIX, and Vol-of-Vol"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/12_VOLATILITY_DERIVATIVES.md
document_type: document
last_reviewed: 2026-11-30
---
# Volatility Derivatives: Variance Swaps, Volatility Swaps, VIX, and Vol-of-Vol

## 1. Introduction

Volatility derivatives are financial instruments whose payoff depends on future realized volatility or variance. They allow investors to trade volatility directly — without holding the underlying — and are essential tools for hedging volatility risk, expressing views on volatility, and managing the volatility risk premium. This chapter covers the main volatility derivatives: **variance swaps**, **volatility swaps**, **gamma swaps**, **VIX futures and options**, **vol-of-vol** products, and **correlation/dispersion trades**. We develop the pricing theory, replication strategies, and practical considerations.

## 2. Variance Swaps

### 2.1 Definition

A **variance swap** is a forward contract on realized variance. The buyer pays a fixed strike $K_{var}$ at maturity and receives the realized variance over the swap period:

$$
\text{Payoff} = N\Bigl(\frac{1}{T}\int_0^T \sigma_t^2\,dt - K_{var}\Bigr),
$$

where $N$ is the notional, $T$ is the maturity, and $\sigma_t$ is the instantaneous volatility of the underlying. The fair strike is the risk-neutral expectation of realized variance:

$$
K_{var} = E^{\mathbb{Q}}\Bigl[\frac{1}{T}\int_0^T \sigma_t^2\,dt\Bigr].
$$

### 2.2 Model-free pricing

The fair variance swap strike can be computed from the European option surface via the **Carr–Madan replication formula**:

$$
K_{var} = \frac{2e^{rT}}{T}\Bigl[\int_0^{F} \frac{P(K)}{K^2}\,dK + \int_{F}^{\infty} \frac{C(K)}{K^2}\,dK\Bigr],
$$

where $C(K), P(K)$ are European call and put prices, $F$ is the forward price, and $r$ is the risk-free rate. This formula is **model-free** — it uses only observed option prices and holds under very general conditions (no-arbitrage, continuous prices). In practice, the integrals are truncated at the wings and discretized over quoted strikes.

### 2.3 Replication strategy

The variance swap can be replicated by a dynamic trading strategy in the underlying and options. The key insight: the realized variance $\int \sigma_t^2 dt$ can be replicated by continuously rebalancing a position in the underlying (capturing gamma) plus a static portfolio of options (capturing the smile). The replication is exact in the continuous-time limit but requires frequent rebalancing in practice.

### 2.4 Volatility swaps

A **volatility swap** pays realized volatility $\sqrt{\frac{1}{T}\int_0^T \sigma_t^2 dt}$ rather than variance. Since volatility is the square root of variance, the vol swap is **convex** in variance — its price depends on the distribution of realized variance, not just its expectation. There is no model-free replication formula; pricing requires a model (e.g., Heston, Bergomi) or a convexity adjustment:

$$
E[\sigma_{RV}] \approx \sqrt{E[v_{RV}]}\Bigl(1 - \frac{\operatorname{Var}(v_{RV})}{8E[v_{RV}]^2}\Bigr),
$$

where $v_{RV} = \frac{1}{T}\int \sigma_t^2 dt$ is realized variance and the correction is the delta-method approximation.

### 2.5 Gamma swaps

A **gamma swap** pays $\frac{1}{T}\int_0^T \sigma_t^2 S_t^2 dt$ — variance weighted by spot squared. It is used to hedge gamma risk in option portfolios. The fair strike is

$$
K_{gamma} = E^{\mathbb{Q}}\Bigl[\frac{1}{T}\int_0^T \sigma_t^2 S_t^2 dt\Bigr],
$$

which depends on the joint distribution of spot and variance — requiring a model (e.g., Heston with correlation).

## 3. VIX and VIX Derivatives

### 3.1 VIX construction

The VIX index is the model-free implied volatility of the S&P 500 over the next 30 days, computed from SPX option prices using a modified Carr–Madan formula:

$$
VIX = 100 \times \sqrt{\frac{2}{T}\sum_i \frac{\Delta K_i}{K_i^2}e^{rT}Q(K_i) - \frac{1}{T}\Bigl(\frac{F}{K_0} - 1\Bigr)^2},
$$

where $Q(K_i)$ is the midpoint of bid-ask quotes for OTM options, $\Delta K_i$ is the strike spacing, $F$ is the forward index level, $K_0$ is the first strike below $F$, and $T$ is time to expiry (in years). The VIX is expressed in annualized percentage terms.

### 3.2 VIX futures

VIX futures are futures contracts on the VIX index. The fair value of a VIX future is the risk-neutral expectation of the future VIX:

$$
F_{VIX}(t,T) = E^{\mathbb{Q}}[VIX_T \mid \mathcal{F}_t].
$$

VIX futures exhibit a **term structure**: in calm markets, futures are typically above spot VIX (contango); in crises, they can be below spot (backwardation). The term structure reflects the market's expectation of future volatility and the variance risk premium.

### 3.3 VIX options

VIX options are options on the VIX index. They are European-style, cash-settled, and expire on Wednesday 30 days before the third Friday of the following month. VIX options are used for:

- **Hedging volatility:** buying VIX calls protects against vol spikes.
- **Trading the VRP:** selling VIX calls/puts earns the variance risk premium.
- **Volatility of volatility:** VIX options have their own smile and skew, reflecting vol-of-vol risk.

### 3.4 VIX futures term structure and trading

The VIX futures curve is a key trading tool:

- **Contango (futures > spot):** normal in calm markets; selling futures earns the roll-down.
- **Backwardation (futures < spot):** in crises; buying futures profits if vol stays high.
- **Calendar spreads:** trade the shape of the term structure.

## 4. Volatility of Volatility (Vol-of-Vol)

### 4.1 Definition

**Vol-of-vol** is the volatility of volatility — the uncertainty in future volatility. In stochastic volatility models, it is the parameter $\xi$ (Heston), $\nu$ (SABR), or $\eta$ (Bergomi) controlling the diffusion of the variance process. Empirically, vol-of-vol is high: realized volatility itself is volatile, with annualized vol-of-vol around 50–100%.

### 4.2 Impact on option prices

Vol-of-vol affects option prices through the **convexity** of the volatility smile:

- **Higher vol-of-vol** → more curvature in the smile (options at all strikes are more expensive relative to ATM).
- **Lower vol-of-vol** → flatter smile (options are cheaper).

This is why calibrating stochastic volatility models requires matching both the level (ATM vol) and the shape (skew and curvature) of the smile — the curvature identifies vol-of-vol.

### 4.3 Vol-of-vol derivatives

Products that trade vol-of-vol directly:

- **Volatility swaps on volatility:** rare but theoretically possible.
- **Options on VIX:** VIX options have vol-of-vol exposure because VIX itself is volatile.
- **Dispersion trades:** trading index vol vs component vols captures correlation and vol-of-vol risk.

### 4.4 Estimation

Vol-of-vol is estimated by:

- **Model calibration:** fitting SV models to the option surface; the vol-of-vol parameter is identified by the smile curvature.
- **Time-series:** computing the volatility of realized volatility over time.
- **Implied:** the VIX's own volatility (VIX of VIX) is a market measure of vol-of-vol.

## 5. Correlation and Dispersion Trading

### 5.1 Correlation swaps

A **correlation swap** pays the realized correlation between two or more underlyings minus a fixed strike. The payoff is

$$
\text{Payoff} = N\Bigl(\rho_{realized} - K_{corr}\Bigr),
$$

where $\rho_{realized}$ is the realized correlation over the swap period. Correlation swaps are used to trade the correlation risk premium — correlations tend to increase in crises, so correlation swaps have a positive risk premium.

### 5.2 Dispersion trading

**Dispersion trading** exploits the difference between index volatility and component volatilities:

- **Short index vol, long component vol:** sell index options (expensive due to correlation premium) and buy component options (cheaper). Profits if correlation decreases.
- **Long index vol, short component vol:** the reverse trade.

The **correlation risk premium** — the difference between implied and realized correlation — is typically positive (implied correlation > realized correlation), making short correlation trades profitable on average.

### 5.3 Basket options

Basket options on multiple underlyings depend on the joint distribution. Pricing requires a copula or multivariate model. The correlation dynamics (from DCC or similar) affect basket option prices significantly.

## 6. Practical Considerations

### 6.1 Liquidity and bid-ask spreads

Volatility derivatives are less liquid than vanilla options. Variance swaps are typically traded OTC with wide bid-ask spreads; VIX futures and options are exchange-traded and more liquid. The bid-ask spread is a significant cost for volatility trading strategies.

### 6.2 Margin and capital requirements

Short volatility positions require significant margin because of tail risk. A short straddle can lose 10x the premium in a vol spike. Proper capital allocation is essential.

### 6.3 Model risk

Pricing volatility derivatives requires models for the volatility process. Different models (Heston, Bergomi, rough volatility) give different prices, especially for path-dependent payoffs. Model risk is a first-order concern.

### 6.4 Regulatory considerations

Volatility derivatives may be subject to position limits, margin requirements, and reporting obligations. The 2018 Volmageddon event led to increased scrutiny of short volatility products.

## 7. Worked Examples

### 7.1 Variance swap pricing

For SPX with $T = 30$ days, suppose the option-implied variance swap strike is $K_{var} = 0.04$ (20% vol). The fair value of a variance swap with notional $N = \$1M$ is zero at inception (the strike is set to the fair value). If realized variance over the month is $0.03$ (17.3% vol), the buyer receives $N(0.03 - 0.04) = -\$10,000$ — a loss. If realized variance is $0.05$ (22.4% vol), the buyer receives $N(0.05 - 0.04) = +\$10,000$. The variance swap is a pure bet on realized vs implied variance.

### 7.2 VIX futures pricing

Suppose VIX spot = 18, 3-month VIX futures = 20, 6-month VIX futures = 22. The market expects vol to rise (or the VRP to compress). A trader selling the 6-month future at 22 and buying the 3-month future at 20 profits if the term structure flattens (e.g., 3-month rises to 21, 6-month falls to 21). The trade is a bet on the shape of the volatility term structure.

### 7.3 Vol-of-vol estimation

For Heston with $v_0 = 0.04$, $\kappa = 2$, $\theta = 0.04$, $\xi = 0.3$, $\rho = -0.7$: the vol-of-vol parameter $\xi = 0.3$ means the standard deviation of variance shocks is $0.3\sqrt{v} \approx 0.3 \times 0.2 = 0.06$ per year — a 30% annualized vol-of-vol relative to variance level. This produces a smile with moderate curvature: 25-delta put IV ≈ 23%, 25-delta call IV ≈ 18%, ATM IV ≈ 20%.

## 8. Summary

Volatility derivatives allow direct trading of volatility without holding the underlying. Variance swaps are the simplest (model-free pricing via replication); volatility swaps and gamma swaps require models due to convexity. VIX futures and options are the most liquid volatility derivatives, with a rich term structure and trading literature. Vol-of-vol is a key parameter in stochastic volatility models, controlling smile curvature. Correlation and dispersion trades exploit the correlation risk premium. All volatility derivatives carry tail risk and require careful risk management.

## 9. References

- Carr, P., & Madan, D. (1998). "Towards a Theory of Volatility Trading." In *Volatility: New Estimation Techniques for Pricing Derivatives*.
- Carr, P., & Wu, L. (2009). "Variance Risk Premiums." *Review of Financial Studies* 22(3), 1311–1341.
- Demeterfi, K., Derman, E., Kamal, M., & Zou, J. (1999). "More Than You Ever Wanted to Know About Volatility Swaps." *Goldman Sachs Quantitative Strategies Research Notes*.
- Gatheral, J. (2006). *The Volatility Surface: A Practitioner's Guide*. Wiley.
- Grunbichler, A., & Longstaff, F. A. (2000). "The Calibrating Model Approach to Hedging and Trading Volatility." *Journal of Derivatives* 7(3), 30–48.
- Sheppard, K. (2007). "Heuristic Approach to the Term Structure of Variance Swap Rates and Black Volatilities." *Working Paper*.
