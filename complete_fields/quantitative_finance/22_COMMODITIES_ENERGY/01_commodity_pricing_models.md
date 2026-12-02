---
title: "22.01 — Commodity Pricing Models: Convenience Yield, Storage Theory, and Gibson–Schwartz"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/01_commodity_pricing_models.md
document_type: document
last_reviewed: 2026-11-30
empirical_evidence: "Convenience yield is countercyclical — it rises"
---
# 22.01 — Commodity Pricing Models: Convenience Yield, Storage Theory, and Gibson–Schwartz

## 1. The Unique Economics of Commodities

Commodities differ fundamentally from financial assets: they are physical
goods with storage costs, convenience yields, and supply-demand dynamics
driven by production, consumption, and inventory cycles. Unlike stocks and
bonds, commodities cannot be valued by discounting future cash flows alone —
their value depends on the physical state of the market: inventory levels,
production capacity, transportation costs, and seasonal demand patterns.

This chapter develops the theory of commodity pricing: spot pricing via
convenience yield, storage theory, the theory of normal backwardation and
contango, and the Gibson–Schwartz two-factor model — the workhorse of
commodity derivatives pricing.

## 2. Spot Pricing and Convenience Yield

### 2.1 The cost-of-carry relationship

For a storable commodity, the spot price $S_0$ and forward price $F(0,T)$
are linked by:

$$F(0,T) = S_0 e^{(r + u - y)T},$$

where $r$ is the risk-free rate, $u$ is the storage cost rate, and $y$ is
the **convenience yield** — the flow of benefits from holding the physical
commodity rather than a futures contract.

The convenience yield $y$ has no direct observable; it is inferred from the
futures curve:

$$y = r + u - \frac{1}{T}\ln\frac{F(0,T)}{S_0}.$$

**Interpretation:**

- $y > 0$ (backwardation): futures below spot; holding physical commodity
  is valuable (e.g., energy in winter, agricultural before harvest).
- $y < 0$ (contango): futures above spot; holding physical commodity is
  costly (storage exceeds benefits).

### 2.2 Convenience yield determinants

The convenience yield depends on:

- **Inventory levels** — low inventories → high convenience yield.
- **Seasonality** — pre-harvest agricultural, pre-winter energy.
- **Demand shocks** — sudden demand spikes raise convenience yield.
- **Substitutability** — easy-to-store commodities have lower convenience
  yield; perishable goods have higher.

**Empirical evidence:** Convenience yield is countercyclical — it rises
when inventories fall and demand is strong. For energy, convenience yield
spikes during supply disruptions ( hurricanes, OPEC cuts).

### 2.3 Worked example: Crude oil convenience yield

Suppose WTI spot = $80/bbl, 1-year futures = $78/bbl, $r = 5\%$, storage
cost $u = 2\%$. Then:

$$y = 0.05 + 0.02 - \ln(78/80) = 0.07 - (-0.0253) = 0.0953 \approx 9.5\%.$$

The 9.5% convenience yield reflects the value of having physical oil
available — high because inventories are low and demand is strong.

## 3. Storage Theory

### 3.1 The theory of storage

Storage theory (Kaldor 1939, Working 1949, Brennan 1958) explains how
storage costs and convenience yields determine the term structure of
futures prices. The key insight: the decision to store depends on the
spread between spot and futures — if the spread exceeds storage costs,
storage is profitable; otherwise, it isn't.

### 3.2 The storage arbitrage condition

For a commodity with storage cost $u$ per unit time, the no-arbitrage
condition is:

$$F(0,T) \leq S_0 e^{(r + u)T},$$

with equality when storage is profitable. If $F > S_0 e^{(r+u)T}$, arbitrageurs
buy spot, store, and sell forward — driving $F$ down. If $F < S_0 e^{(r+u)T}$,
the reverse trade is profitable — driving $F$ up.

**But:** The convenience yield complicates this. If holding the physical
commodity provides benefits $y$, the arbitrage condition becomes:

$$F(0,T) = S_0 e^{(r + u - y)T}.$$

When $y$ is high (low inventories), backwardation is possible even with
storage costs — the convenience yield offsets them.

### 3.3 Inventory and term structure

The theory of storage predicts:

- **Low inventories** → high convenience yield → backwardation.
- **High inventories** → low convenience yield → contango.
- **Storage capacity constraints** → when inventories hit capacity,
  convenience yield spikes and backwardation deepens.

**Empirical evidence:** The futures curve is backwardated when inventories
are low (e.g., oil in 2008, agricultural commodities before harvest) and
in contango when inventories are high (e.g., oil in 2015–16 glut).

## 4. Normal Backwardation and Contango

### 4.1 Normal backwardation

**Normal backwardation** occurs when futures prices are below expected
spot prices — producers hedge by selling futures at a discount to expected
spot, and speculators earn a risk premium for providing insurance.

$$E[S_T] > F(0,T) \Rightarrow \text{backwardation}.$$

This is "normal" because producers (hedgers) are naturally short futures
to lock in prices, and speculators (long futures) demand a premium for
bearing price risk.

### 4.2 Contango

**Contango** occurs when futures prices are above expected spot prices —
storage costs dominate, and the futures curve reflects the cost of carry.

$$E[S_T] < F(0,T) \Rightarrow \text{contango}.$$

Contango is common for commodities with high storage costs and abundant
supply (e.g., natural gas in summer, agricultural commodities post-harvest).

### 4.3 The empirical pattern

For most commodities, the term structure alternates between backwardation
and contango depending on inventory cycles:

- **Energy:** Backwardated during supply disruptions, contango during
gluts.
- **Agriculture:** Backwardated pre-harvest, contango post-harvest.
- **Metals:** Generally contango (low storage costs, abundant supply).

## 5. The Gibson–Schwartz Two-Factor Model

### 5.1 Model setup

The Gibson–Schwartz (1990) model is the standard two-factor model for
commodity pricing. It assumes the spot price $S$ and convenience yield $y$
follow correlated stochastic processes:

$$dS = (r - y)S \, dt + \sigma_1 S \, dW_1,$$

$$dy = \kappa(\alpha - y) \, dt + \sigma_2 \, dW_2,$$

where:

- $r$ is the risk-free rate.
- $\sigma_1$ is the volatility of the spot price.
- $\kappa$ is the mean-reversion speed of the convenience yield.
- $\alpha$ is the long-term mean of the convenience yield.
- $\sigma_2$ is the volatility of the convenience yield.
- $\rho = \text{corr}(dW_1, dW_2)$ is the correlation between spot and
  convenience yield shocks.

### 5.2 Economic interpretation

- **Spot price** follows a geometric Brownian motion with drift adjusted
  for convenience yield — when convenience yield is high, the spot price
  tends to rise (backwardation).
- **Convenience yield** is mean-reverting — it can't stay high or low
  forever; it reverts to a long-term mean $\alpha$.
- **Correlation** — typically negative: when spot prices rise (demand
  shock), convenience yield rises (scarcity), so $\rho < 0$.

### 5.3 Futures pricing formula

The Gibson–Schwartz model gives an analytical formula for futures prices:

$$F(S, y, T) = S \exp\left[ -y \frac{1 - e^{-\kappa T}}{\kappa}
+ \alpha \left(T - \frac{1 - e^{-\kappa T}}{\kappa}\right) - \frac{\sigma_2^2}{4\kappa}
\left(\frac{1 - e^{-2\kappa T}}{2\kappa} - 2\frac{1 - e^{-\kappa T}}{\kappa}\right)\right].$$

For options, the model requires numerical methods (finite differences or
Monte Carlo) because the convenience yield is stochastic.

### 5.4 Calibration

Calibrate the model to market data:

1. **Spot price** $S$ — observed directly.
2. **Convenience yield** $y$ — inferred from futures curve:
   $$y = r + u - \frac{1}{T}\ln\frac{F(0,T)}{S}.$$
3. **Volatility** $\sigma_1$ — historical spot price volatility.
4. **Mean reversion** $\kappa$ — estimated from convenience yield time series.
5. **Long-term mean** $\alpha$ — long-run average convenience yield.
6. **Correlation** $\rho$ — estimated from spot and convenience yield
   returns.

**Worked example:** Suppose WTI crude oil with $S = \$80$, $F(1Y) = \$78$,
$r = 5\%$, $u = 2\%$. Then $y = 0.05 + 0.02 - \ln(78/80) = 9.5\%$. Estimate
$\kappa = 1.5$ (mean reversion speed), $\alpha = 3\%$ (long-term mean),
$\sigma_1 = 30\%$, $\sigma_2 = 15\%$, $\rho = -0.3$.

## 6. Alternative Models

### 6.1 Schwartz (1997) three-factor model

Adds stochastic interest rates to Gibson–Schwartz:

$$dr = a(b - r)dt + \sigma_3 dW_3.$$

More realistic but more complex; rarely used in practice.

### 6.2 Clewlow–Strickland model

Simplified version with convenience yield following arithmetic Brownian
motion rather than mean-reverting. Easier to calibrate but less realistic.

### 6.3 Multi-factor models

Some commodities (e.g., oil) have multiple sources of risk: supply shocks,
demand shocks, inventory shocks. Multi-factor models (e.g., Lucia & Schwartz
2002) capture these better but are harder to calibrate.

## 7. Empirical Evidence

### 7.1 Convenience yield behavior

- **Countercyclical** — rises when inventories fall.
- **Mean-reverting** — reverts to long-term mean over 1–3 years.
- **Volatile** — spikes during supply disruptions.

### 7.2 Term structure dynamics

- **Energy:** Highly backwardated during disruptions, contango during gluts.
- **Agriculture:** Seasonal backwardation/contango pattern.
- **Metals:** Generally contango (low storage costs).

### 7.3 Model performance

- **Gibson–Schwartz** outperforms Black–Scholes for commodity options.
- **Mean reversion** of convenience yield is crucial for long-dated options.
- **Calibration** is sensitive to futures curve; small errors in $y$
  propagate to option prices.

## 8. Worked Example: Futures Pricing

**Given:** Gibson–Schwartz parameters for WTI crude oil:

- $S = \$80$, $y = 9.5\%$, $\kappa = 1.5$, $\alpha = 3\%$, $\sigma_2 = 15\%$, $T = 1$ year.

**Step 1: Compute expected convenience yield at T**

$$E[y_T] = \alpha + (y_0 - \alpha)e^{-\kappa T} = 0.03 + (0.095 - 0.03)e^{-1.5} = 0.03 + 0.065 \times 0.223 = 0.0445.$$

**Step 2: Compute futures price**

Using the Gibson–Schwartz formula (simplified for illustration):

$$F \approx S \times \exp\left(-\int_0^T E[y_t] dt\right) \approx 80 \times \exp\left(-0.06 \times 1\right) = 80 \times 0.942 = \$75.4.$$

The futures price is below spot because convenience yield is high —
backwardation.

## 9. Key References

- Gibson, R. and Schwartz, E. S., "Stochastic Convenience Yield and the
  Pricing of Oil Contingent Claims," *Journal of Finance* 45(3), 1990.
- Schwartz, E. S., "The Stochastic Behavior of Commodity Prices: Implications
  for Valuation and Hedging," *Journal of Finance* 52(3), 1997.
- Working, H., "The Theory of Price of Storage," *American Economic
  Review* 39(6), 1949.
- Brennan, M. J., "The Supply of Storage," *American Economic Review*
  48(1), 1958.
- Kaldor, N., "Speculation and Economic Stability," *Review of Economic
  Studies* 7(1), 1939.
- Gorton, G. and Rouwenhorst, K. G., "Facts and Fantasies about Commodity
  Futures," *Financial Analysts Journal* 62(2), 2006.
