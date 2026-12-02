---
title: "22.15 — Commodity Volatility, Options, and Tail Risk"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/15_commodity_volatility.md
document_type: document
last_reviewed: 2026-11-30
---
# 22.15 — Commodity Volatility, Options, and Tail Risk

## 1. Commodity Volatility Dynamics

Commodity volatility differs fundamentally from equity volatility:

- **Mean reversion:** Volatility spikes during supply shocks (weather,
  geopolitics, demand surges) then reverts — faster than equities.
- **Seasonality:** Agricultural volatility peaks pre-harvest; energy
  volatility peaks in winter.
- **Jump component:** Discrete jumps (OPEC announcements, weather events)
  are more important than in equities.
- **Skew:** Downside skew varies — energy has upside skew (supply shocks
  raise prices), agriculture mixed.

This chapter covers commodity volatility models, options pricing, and
tail-risk management for commodity exposures.

## 2. Volatility Models for Commodities

### 2.1 GARCH extensions

Standard GARCH(1,1) captures volatility clustering but not commodity
specifics. Extensions:

- **GJR-GARCH:** Asymmetric response — negative returns increase vol more
  than positive (leverage effect analog).
- **EGARCH:** Exponential GARCH — better for heavy tails.
- **Component GARCH:** Separates permanent and transitory volatility.

### 2.2 Stochastic volatility

The Gibson–Schwartz model (22.01) already has stochastic convenience
yield; spot volatility itself can be modeled stochastically:

$$dS = (r - y)S dt + \sigma S dW_1,$$
$$d\sigma = \kappa_\sigma(\theta_\sigma - \sigma)dt + \xi \sigma dW_2.$$

### 2.3 Jump-diffusion

Commodity prices jump on discrete events:

$$\frac{dS}{S} = (r - y - \lambda k)dt + \sigma dW + (e^J - 1)dN,$$

where $N$ is a Poisson process with intensity $\lambda$ and jump sizes $J$
lognormal. Calibration requires option data across strikes/maturities.

## 3. Commodity Options Markets

### 3.1 Exchange-traded options

- **NYMEX/COMEX:** Crude oil, natural gas, gasoline, heating oil, gold,
  silver options.
- **CBOT:** Corn, wheat, soybean options.
- **ICE:** Sugar, coffee, cotton, cocoa options.
- **LME:** Base metal options (limited).

### 3.2 OTC options

Banks offer structured commodity options:

- **Exotics:** Asian, barrier, basket, spread options.
- **Swing options:** Right to take/withdraw volumes (gas, power).
- **Weather options:** Temperature/rainfall-linked payoffs (22.09).

### 3.3 Options pricing

- **Black-76 model:** For futures options — standard for commodity
  options on futures.
- **Gibson–Schwartz:** For spot options — accounts for stochastic
  convenience yield.
- **Stochastic volatility models:** Heston-style extensions for commodity
  options with volatility smile.

## 4. Volatility Trading Strategies

### 4.1 Directional volatility

- **Long vol:** Buy straddles/strangles when vol is low and expecting
  spike (pre-harvest, pre-OPEC meeting).
- **Short vol:** Sell options when vol is high and expecting mean
  reversion — risky due to jump risk.

### 4.2 Volatility spreads

- **Calendar spreads:** Trade vol term structure.
- **Skew trades:** Trade implied vs realized skew.
- **Correlation trades:** Basket options on commodity indices.

### 4.3 Tail hedging

- **Protective puts:** Hedge downside on physical positions.
- **Collars:** Reduce cost of protection.
- **Tail hedges:** Deep OTM puts for crash protection — expensive but
  pays off in crises.

## 5. Tail Risk in Commodity Markets

### 5.1 Historical crashes

- **Oil 2008:** WTI -70% in 5 months.
- **Oil 2020:** WTI -300% (negative prices, May futures).
- **Natgas 2022:** TTF +500% (Ukraine war).
- **Power 2022:** European power prices +10×.
- **Agriculture 2022:** Wheat +50% (Ukraine invasion).

### 5.2 Tail risk management

- **Position limits:** Cap exposure to any single commodity.
- **Stop-losses:** Exit on adverse moves (but gaps can blow through).
- **Diversification:** Spread across uncorrelated commodities.
- **Options hedges:** Tail protection via OTM options.
- **Stress testing:** Scenario analysis for extreme moves.

## 6. Worked Example: Commodity Options Trade

**Scenario:** Pre-OPEC meeting, WTI at $75, implied vol 35% (elevated).

**Trade:** Sell 1-month $80 call / $70 put strangle (short strangle).

**Position:** Sell 10 calls at $80 strike, sell 10 puts at $70 strike.

**Premium collected:** ~$3/bbl each = $60k total.

**Outcomes:**

- **Oil stays $70–80:** Keep premium = $60k profit.
- **Oil spikes to $95 (OPEC cut):** Calls lose $15/bbl × 10 = $150k loss.
- **Oil crashes to $55 (demand shock):** Puts lose $15/bbl × 10 = $150k loss.

**Risk:** Unlimited loss on calls, large loss on puts — short options
have asymmetric risk.

## 7. Key References

- Gibson, R. and Schwartz, E. S., "Stochastic Convenience Yield and the
  Pricing of Oil Contingent Claims," *Journal of Finance* 45(3), 1990.
- Schwartz, E. S., "The Stochastic Behavior of Commodity Prices,"
  *Journal of Finance* 52(3), 1997.
- Black, F., "The Pricing of Commodity Contracts," *Journal of Financial
  Economics* 3(1–2), 1976 — Black-76 model.
- Gorton, G. and Rouwenhorst, K. G., "Facts and Fantasies about Commodity
  Futures," *Financial Analysts Journal* 62(2), 2006.
- CME, NYMEX, ICE options specifications.
