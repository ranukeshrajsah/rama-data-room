---
title: "18 — Convertible Arbitrage and Capital Structure Arbitrage"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/18_convertible_arbitrage.md
document_type: document
last_reviewed: 2026-11-30
---
# 18 — Convertible Arbitrage and Capital Structure Arbitrage

## 18.1 Convertible Arbitrage

**Convertible arbitrage** exploits pricing inefficiencies in convertible bonds — securities that can be converted into equity. The strategy:

1. **Long convertible bond:** buy the convertible.
2. **Short the underlying stock:** hedge the equity delta.
3. **Profit from mispricing:** the convertible's implied volatility or credit spread is mispriced relative to the stock and bond markets.

## 18.2 Convertible Bond Mechanics

A convertible bond combines a straight bond with an equity call option:

$$V_{conv} = V_{bond} + V_{option},$$

where $V_{bond}$ is the value of the bond component (coupon + principal) and $V_{option}$ is the value of the conversion option.

**Key terms:**
- **Conversion ratio:** shares received per bond (e.g., 20 shares per $1,000 bond).
- **Conversion price:** bond principal / conversion ratio (e.g., $50/share).
- **Call protection:** issuer cannot call for a period (e.g., 5 years).
- **Put option:** holder can put back to issuer at par (e.g., after 3 years).
- **Coupon:** typically 1–5%, lower than straight bonds.

## 18.3 Greeks and Hedging

### 18.3.1 Delta

Delta measures sensitivity to stock price:

$$\Delta = \frac{\partial V_{conv}}{\partial S}.$$

Delta ranges from ~0 (deep out-of-the-money) to ~1 (deep in-the-money). The arbitrageur shorts $\Delta \times$ bond notional in shares.

### 18.3.2 Gamma

Gamma measures delta sensitivity:

$$\Gamma = \frac{\partial^2 V_{conv}}{\partial S^2}.$$

Convertible bonds have positive gamma — the position benefits from large stock moves (convexity).

### 18.3.3 Vega

Vega measures sensitivity to implied volatility:

$$\nu = \frac{\partial V_{conv}}{\partial \sigma}.$$

Convertible bonds have positive vega — the option component gains value when vol rises.

### 18.3.4 Credit spread

Convertible bonds also have credit risk — the bond component loses value if credit spreads widen. The arbitrageur must hedge credit risk (e.g., short CDS or buy protection).

## 18.4 Arbitrage Strategies

### 18.4.1 Volatility arbitrage

When implied vol on the convertible is lower than expected realized vol, buy the convertible and short stock — profit from vol convergence.

### 18.4.2 Credit arbitrage

When the convertible's credit spread is wider than the issuer's straight bonds, buy the convertible (which has equity upside) and short the straight bond — profit from spread convergence.

### 18.4.3 Relative value

When the convertible is cheap relative to its bond and option components, buy the convertible and short the replicating portfolio.

## 18.5 Worked Example

**Convertible:** $1,000 bond, 2% coupon, 5 years to maturity, conversion ratio 20 shares, conversion price $50, stock price $55, IV 40%, credit spread 300 bp.

**Valuation:**
- Bond component: $950 (present value of coupons + principal at credit-adjusted discount rate).
- Option component: $80 (20 shares × $55 × option value ~0.073).
- Total: $1,030 — trading at $1,020 → cheap by $10.

**Arbitrage:** buy convertible at $1,020, short 20 × delta (~0.6) = 12 shares at $55 = $660, buy straight bond at $950. Net investment: $1,020 - $660 - $950 = -$590 (short position). At maturity: receive 20 shares worth $1,100 + bond principal $1,000 = $2,100. Cover short: buy 12 shares at $55 = $660. Profit: $2,100 - $660 - $590 = $850 over 5 years.

## 18.6 Risk Management

### 18.6.1 Delta risk

- **Hedge:** short stock to match delta; rebalance daily.
- **Gamma risk:** positive gamma benefits from large moves; negative gamma in some structures.

### 18.6.2 Credit risk

- **Issuer default:** convertible issuer may default; hedge with CDS.
- **Spread widening:** credit spreads may widen; monitor and hedge.

### 18.6.3 Liquidity risk

- **Convertible market:** less liquid than stocks or bonds; position sizing matters.
- **Exit risk:** may be difficult to exit large positions.

## 18.7 Capital Structure Arbitrage

**Capital structure arbitrage** trades relative value between different parts of a company's capital structure:

- **Senior vs. subordinated debt:** trade the spread between senior and subordinated bonds.
- **Debt vs. equity:** trade the relative value of debt and equity (e.g., when equity is cheap relative to debt).
- **Cross-border:** trade the same issuer's debt in different currencies or jurisdictions.

## 18.8 Economics and Performance

- **Target return:** 8–12% annually with ~10% volatility.
- **Sharpe ratio:** ~0.8–1.2.
- **Capacity:** $1–5B per strategy.

## 18.9 Lessons Learned

1. **Model risk is high** — convertible pricing models are complex; calibration is critical.
2. **Credit risk is real** — convertible issuers are often lower-rated; credit hedging is essential.
3. **Liquidity is limited** — convertibles are less liquid; size positions appropriately.
4. **Event risk** — conversions, calls, puts create discrete events that affect pricing.

## 18.10 References

- Tsiveriotis, K. and Fernandes, C. (1998), "Valuing Convertible Bonds with Credit Risk," *Journal of Fixed Income*.
- Ammann, M. et al. (2003), "Convertible Bonds: Analysis and Valuation," *Springer*.
- Calamos, S. G. (1998), *Convertible Securities: Tools for Financial Analysis*.
- Hedge fund industry resources on convertible arbitrage.
