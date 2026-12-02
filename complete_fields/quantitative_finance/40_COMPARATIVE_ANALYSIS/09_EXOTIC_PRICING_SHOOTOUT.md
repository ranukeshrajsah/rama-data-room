---
title: "Comparative Analysis — Exotic Pricing Shootout: BSM vs Heston vs Rough Volatility for Path-Dependent Options"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/09_EXOTIC_PRICING_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of Black–Scholes–Merton, Heston stochastic volatility, and rough volatility models for pricing exotic/path-dependent options (barriers, Asians, lookbacks, cliquets, variance swaps)."
---
# Comparative Analysis — Exotic Pricing Shootout: BSM vs Heston vs Rough Volatility for Path-Dependent Options

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of Black–Scholes–Merton, Heston stochastic volatility, and rough volatility models for pricing exotic/path-dependent options (barriers, Asians, lookbacks, cliquets, variance swaps).

---

## 1. Theoretical Foundations

| Dimension | BSM | Heston | Rough Vol (rBergomi / rHeston) |
|-----------|-----|--------|-------------------------------|
| Volatility | Constant $\sigma$ | Stochastic (CIR) | Stochastic (fractional) |
| Path dependence | Only via terminal $S_T$ | Via variance path | Via rough variance path |
| Smile | None | Yes (skew + convexity) | Yes (power-law skew) |
| Exotic pricing | Analytic for Europeans; MC/PDE for path-dependent | MC/PDE/Fourier | MC only (no closed form) |
| Computation | Instant (European) | Fast–medium | Slow (rough paths) |
| Calibration | 1 parameter | 5 parameters | 4 parameters |

**Key distinction:** BSM assumes constant volatility — only suitable for European options on non-volatile underlyings. Heston adds stochastic volatility — better for equity/FX but still Markovian. Rough vol adds fractional noise — best for equity index but computationally expensive.

---





## 2. Black–Scholes–Merton (BSM)

### 2.1 Model

$$dS_t = (r-q)S_t dt + \sigma S_t dW_t, \quad dW_t \sim N(0,dt).$$

- **European options:** closed-form (Black–Scholes formula).
- **Path-dependent options:** no closed form — requires Monte Carlo or PDE.
- **Critical flaw for exotics:** constant volatility means no smile/skew — misprices barrier options (which are sensitive to volatility dynamics), Asian options (which depend on the volatility path), and lookback options (extreme value dependent).

### 2.2 When BSM "Works" for Exotics

- **Deep ITM/OTM barriers:** when the option is far from the barrier, volatility dynamics matter less.
- **Short maturities:** less time for volatility to vary.
- **Low-volatility underlyings:** constant vol is a reasonable approximation.

**Verdict:** BSM is a baseline for teaching and quick estimates; **not suitable for production exotic pricing** except in trivial cases.

---

## 3. Heston Stochastic Volatility

### 3.1 Model

$$dS_t = (r-q)S_t dt + \sqrt{v_t}S_t dW_t^S, \quad dv_t = \kappa(\theta - v_t)dt + \sigma_v \sqrt{v_t}dW_t^v, \quad d\langle W^S, W^v\rangle = \rho dt.$$

### 3.2 Exotic Pricing

- **Monte Carlo:** simulate $(S_t, v_t)$ jointly — standard approach.
- **PDE:** 2-D PDE in $(S, v)$ — fast for European, slower for path-dependent.
- **Fourier methods:** characteristic function available — fast for European, less so for path-dependent.
- **Quasi-Monte Carlo:** randomized QMC improves convergence for smooth payoffs.

### 3.3 Performance by Exotic Type

| Exotic | Heston vs BSM | Heston vs Rough | Notes |
|--------|---------------|-----------------|-------|
| Barrier options | Much better (vol dynamics matter) | Slightly worse (rough better for equity) | Heston standard for FX barriers |
| Asian options | Better (vol path matters) | Comparable | Heston good for equity Asians |
| Lookback options | Much better (extreme values) | Rough better for SPX | Heston standard for FX lookbacks |
| Cliquet options | Much better (forward smile) | Rough better for equity | Heston good for equity cliquets |
| Variance swaps | Better (vol dynamics) | Rough better for equity | Heston standard for variance swaps |
| Basket options | Better (correlation + vol) | Rough better for index | Heston standard for baskets |

---

## 4. Rough Volatility (rBergomi / rHeston)

### 4.1 Model (rBergomi)

$$\frac{dS_t}{S_t} = \sqrt{v_t}dW_t, \quad v_t = \xi_0(t)\exp\left(\eta W_t^H - \frac{\eta^2}{2}t^{2H}\right),$$

where $W_t^H$ is fractional Brownian motion with $H \approx 0.1$.

### 4.2 Exotic Pricing

- **Monte Carlo only:** no PDE (non-Markovian), no closed-form characteristic function for most exotics.
- **Hybrid scheme:** efficient simulation of rough paths (Bennedsen–Lunde–Pakkanen 2017).
- **rHeston:** Markovian approximation of rough Heston — allows PDE/Fourier methods but loses some roughness benefits.

### 4.3 Performance

- **Best for:** equity index exotics (SPX barriers, Asians, cliquets) — reproduces power-law skew and realistic forward smile.
- **Worse for:** FX/rates exotics — Heston/SABR better suited.
- **Computational cost:** 10–100× slower than Heston for Monte Carlo.

---

## 5. Empirical Evidence

- **Barrier options:** Heston significantly outperforms BSM for equity/FX barriers (vol dynamics matter). Rough vol slightly better than Heston for SPX barriers.
- **Asian options:** Heston and rough vol both outperform BSM; rough vol slightly better for SPX.
- **Variance swaps:** Heston and rough vol both capture volatility dynamics; rough vol better for SPX variance swaps.
- **Cliquet options:** Heston good for equity cliquets; rough vol better for SPX cliquets; local vol fails badly (wrong forward smile).

---

## 6. Regime Dependence

| Regime/Asset | Best model | Why |
|--------------|-----------|-----|
| Equity index exotics (SPX) | Rough vol (research) / Heston (production) | Power-law skew, realistic dynamics |
| FX exotics | Heston or SABR-LMM | Market standard, good fit |
| Rates exotics | SABR-LMM or LMM | Market convention, curve dynamics |
| Quick estimates | BSM | Speed, simplicity |
| Production exotic desk | SLV or Heston | Vanilla consistency + dynamics |
| Research / cutting-edge | Rough vol | State-of-the-art for equity index |

---

## 7. Recommendation Matrix

| Exotic type | BSM | Heston | Rough vol | Best choice |
|-------------|-----|--------|-----------|-------------|
| European (baseline) | ✓ | ✓ | ✓ | BSM (speed) |
| Barrier (equity) | ✗ | ✓ | ✓✓ | Rough vol / Heston |
| Barrier (FX) | ✗ | ✓ | — | Heston / SABR |
| Asian (equity) | ✗ | ✓ | ✓ | Heston / Rough vol |
| Lookback (equity) | ✗ | ✓ | ✓✓ | Rough vol / Heston |
| Cliquet (equity) | ✗ | ✓ | ✓✓ | Rough vol / Heston |
| Variance swap | ✗ | ✓ | ✓✓ | Rough vol / Heston |
| Basket (index) | ✗ | ✓ | ✓ | Heston / Rough vol |
| Rates exotic | ✗ | — | — | SABR-LMM / LMM |
| Real-time pricing | ✓ | ✓ | ✗ | BSM / Heston |

**Bottom line:** BSM is only suitable for European options or trivial exotics; Heston is the production standard for most equity/FX exotics; rough vol is the best research model for equity index exotics but computationally expensive. For production exotic desks, SLV (stochastic-local vol) is often preferred over pure Heston or rough vol.

**Canonical references:** Black & Scholes (1973); Heston (1993); Gatheral–Jaisson–Rosenbaum (2018); Guyon & Henry-Labordère (2013); Glasserman (2004); Andersen (2008) for Heston simulation.
