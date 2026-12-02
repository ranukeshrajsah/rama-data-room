---
title: "Comparative Analysis — Option Pricing and Volatility Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/01_OPTION_PRICING_VOLATILITY_COMPARISON.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Systematic comparison of option pricing models: Black–Scholes, Heston, local vol, SLV, SABR, Merton JD, VG, rough volatility — assumptions, empirical fit, and when each wins."
---
# Comparative Analysis — Option Pricing and Volatility Models

**Status:** Deep
**Scope:** Systematic comparison of option pricing models: Black–Scholes, Heston, local vol, SLV, SABR, Merton JD, VG, rough volatility — assumptions, empirical fit, and when each wins.

---

## 1. Model Comparison Matrix

| Model | Volatility Dynamics | Smile | Skew | Term Structure | Exotic Fit | Calibration | Computational Cost |
|-------|--------------------|-------|------|----------------|------------|-------------|--------------------|
| Black–Scholes | Constant | None | None | Flat | Poor | Instant | Instant |
| Heston | Stochastic (CIR) | Yes | Yes | Yes | Moderate | Medium | Fast |
| Local Vol (Dupire) | Deterministic local | Exact | Exact | Exact | Poor dynamics | Medium | Medium |
| SLV | Stochastic + local | Exact | Yes | Exact | Good | Slow | Slow |
| SABR | Stochastic (lognormal vol) | Yes | Yes | Per-expiry | Moderate | Fast | Instant |
| Merton JD | Jump-diffusion | Yes | Yes | Limited | Poor | Medium | Fast |
| Variance Gamma | Infinite activity jumps | Yes | Yes | Limited | Poor | Medium | Fast |
| CGMY | Flexible jumps | Yes | Yes | Limited | Poor | Medium | Fast |
| Rough Vol | Fractional Brownian | Yes | Yes | Yes | Good | Slow | Slow |

---




## 2. Detailed Comparisons

### 2.1 Black–Scholes vs. Heston

| Aspect | Black–Scholes | Heston |
|--------|---------------|--------|
| **Assumption** | Constant volatility | Stochastic volatility (CIR) |
| **Smile** | None (flat implied vol) | Produces smile/skew |
| **Parameters** | 1 (σ) | 5 (κ, θ, σ_v, ρ, v₀) |
| **Calibration** | Instant (implied vol inversion) | Minutes (optimization) |
| **Greeks** | Closed-form | Semi-closed-form or AD |
| **Empirical fit** | Poor for equity index options | Good for SPX, good for FX |
| **When to use** | Teaching, quick estimates, baseline | Equity/FX index options, volatility trading |

**Empirical evidence:** Heston (1993) showed SV models fit smile better than BS. Gatheral (2006) documents Heston's limitations for long maturities and extreme strikes.

**Verdict:** Heston wins for realistic smile; BS wins for speed and simplicity.

### 2.2 Heston vs. Local Vol

| Aspect | Heston | Local Vol (Dupire) |
|--------|-------|---------------------|
| **Volatility** | Stochastic, mean-reverting | Deterministic function of (S,t) |
| **Smile dynamics** | "Sticky delta" (moves with spot) | "Sticky strike" (fixed by strike) |
| **Vanilla fit** | Approximate (calibration error) | Exact (by construction) |
| **Exotic pricing** | Consistent with vanilla dynamics | Inconsistent with vanilla dynamics |
| **Forward smile** | Realistic | Wrong (mean-reverts to ATM) |
| **Calibration** | 5 parameters | Full surface (interpolation) |

**Key insight:** Local vol fits European options perfectly but produces wrong dynamics for forward-starting options. Bergomi (2005) showed local vol's implied forward vol is unrealistic.

**Verdict:** Local vol for exact vanilla fit + fast exotics; Heston for realistic dynamics.

### 2.3 Local Vol vs. SLV

| Aspect | Local Vol | SLV |
|--------|-----------|-----|
| **Vanilla fit** | Exact | Exact |
| **Smile dynamics** | Wrong | Correct (stochastic component) |
| **Exotic fit** | Poor for forward-starting | Good for most exotics |
| **Calibration** | Direct (Dupire) | Iterative (leverage function) |
| **Computational cost** | Medium | High |

**Verdict:** SLV is industry standard for exotic desks; local vol for simpler applications.

### 2.4 Heston vs. SABR

| Aspect | Heston | SABR |
|--------|-------|------|
| **Asset class** | Equities, FX | Interest rates, FX |
| **Mean reversion** | Yes (variance) | No (vol follows GBM) |
| **Parameters** | 5 | 4 (α, β, ρ, ν) |
| **Calibration** | Global (all expiries) | Per-expiry (α, ρ, ν; β global) |
| **Arbitrage** | No static arbitrage | Static arbitrage possible (original SABR) |
| **Exotics** | Full model | Approximate (implied vol only) |

**Verdict:** SABR for rates/FX smile quoting; Heston for full equity/FX model.

### 2.5 Merton JD vs. Heston

| Aspect | Merton JD | Heston |
|--------|-----------|--------|
| **Volatility source** | Jumps + diffusion | Continuous stochastic vol |
| **Smile** | Skew from jumps | Skew from correlation ρ |
| **Term structure** | Limited | Yes |
| **Calibration** | Easier (fewer params) | Harder (5 params) |
| **Short maturity** | Better for crashes | Can struggle with short maturities |
| **Long maturity** | Jumps diversify away | Better term structure |

**Verdict:** Merton JD for short-dated/event risk; Heston for general equity/FX.

### 2.6 Variance Gamma vs. Heston

| Aspect | VG | Heston |
|--------|-----|--------|
| **Process** | Pure jump (infinite activity) | Continuous diffusion + CIR vol |
| **Parameters** | 3 (σ, ν, θ) | 5 |
| **Smile** | Good for short maturities | Good for all maturities |
| **Term structure** | Limited | Yes |
| **Calibration** | Easier | Harder |
| **Exotic pricing** | Fourier methods | Fourier/PDE |

**Verdict:** VG for parsimonious European options; Heston for full model.

### 2.7 Rough Volatility vs. Heston

| Aspect | Rough Vol | Heston |
|--------|-----------|--------|
| **Volatility process** | Fractional Brownian (H~0.1) | CIR (H=0.5) |
| **Smile power law** | T^(H-0.5) ≈ T^-0.4 | T^-0.5 |
| **Term structure** | Flat ATM vol | Mean-reverting |
| **Parameters** | 4 (ξ₀, η, H, ρ) | 5 |
| **Calibration** | Hard (fractional simulation) | Medium |
| **Empirical fit** | Excellent for SPX | Good but imperfect |
| **Maturity** | All | All |

**Verdict:** Rough vol is state-of-the-art for equity index; Heston still standard for production.

---

## 3. Empirical Evidence Summary

| Finding | Evidence | Source |
|---------|----------|--------|
| Heston fits smile better than BS | R² improvement ~20–40% | Heston (1993), Gatheral (2006) |
| Local vol fails forward smile | Forward vol mean-reverts unrealistically | Bergomi (2005) |
| SLV needed for exotics | Barrier/lookback pricing errors | Guyon-Henry-Labordère (2012) |
| SABR standard for rates | Market convention since 2002 | Hagan et al. (2002) |
| Rough vol fits SPX best | Power-law skew, flat ATM | Gatheral et al. (2018) |
| Merton JD good for crashes | Short-maturity skew | Merton (1976) |
| VG parsimonious for Europeans | 3 params fit smile | Madan et al. (1998) |

---

## 4. When Each Model Wins

| Use Case | Best Model | Why |
|----------|------------|-----|
| Teaching/basic pricing | Black–Scholes | Simplicity, closed-form |
| Equity index options | Heston or Rough Vol | Realistic smile/skew |
| FX options | SABR or Heston | Market convention, good fit |
| Interest rate options | SABR or LMM | Smile dynamics, calibration |
| Exotic options (barrier, lookback) | SLV or Local Vol + MC | Vanilla consistency + dynamics |
| Short-dated/event options | Merton JD or VG | Jump risk, skew |
| Variance swaps | Rough Vol or Heston | Volatility dynamics |
| American options | Binomial tree or PDE | Early exercise |
| Basket/spread options | Monte Carlo or PDE | High-dimensional |
| Real-time pricing | Black–Scholes or SABR | Speed critical |

---

## 5. Practical Recommendations

1. **Start with Black–Scholes** for baseline; calibrate implied vol surface.
2. **Use Heston** for equity/FX index options where smile matters.
3. **Use SABR** for rates/FX where market convention is SABR.
4. **Use SLV** for exotic desks requiring vanilla consistency + realistic dynamics.
5. **Use rough vol** for cutting-edge equity index work (if computational resources allow).
6. **Always validate:** Put-call parity, butterfly/calendar arbitrage, Feller condition.
7. **Model risk:** Document model choice rationale; stress test against alternative models.
