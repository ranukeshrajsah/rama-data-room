---
title: "Comparative Analysis — Volatility Surface and Calibration Shootout: Heston vs SABR vs Local Vol vs Rough Vol"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/03_VOL_SURFACE_CALIBRATION_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of the four dominant equity/index volatility models for surface fitting, calibration stability, smile dynamics, and exotic pricing."
---
# Comparative Analysis — Volatility Surface and Calibration Shootout: Heston vs SABR vs Local Vol vs Rough Vol

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of the four dominant equity/index volatility models for surface fitting, calibration stability, smile dynamics, and exotic pricing.

---

## 1. Theoretical Foundations

| Dimension | Heston (1993) | SABR (Hagan 2002) | Local Vol (Dupire 1994) | Rough Vol (Gatheral–Jaisson–Rosenbaum 2018) |
|-----------|---------------|-------------------|--------------------------|--------------------------------------------|
| State | Spot + CIR variance | Forward + lognormal vol | Spot only (deterministic vol fn) | Spot + Volterra variance |
| Volatility process | Mean-reverting CIR, $H=0.5$ | GBM vol-of-vol, no mean reversion | $\sigma(S,t)$ — function, not process | Fractional BM, $H\approx 0.1$ |
| Parameters | 5 ($\kappa,\theta,\sigma_v,\rho,v_0$) | 4 per slice ($\alpha,\beta,\rho,\nu$) | Entire surface | 4 ($\xi_0,\eta,H,\rho$) |
| Dynamics | Markovian 2-D diffusion | Per-slice parametric | Deterministic surface | Non-Markovian (fractional) |
| Smile skew | $\rho$ (correlation) | $\rho$ | From surface shape | $H$, $\rho$ |
| Smile convexity | $\sigma_v$ (vol-of-vol) | $\nu$ | From surface shape | $\eta$ |
| Term structure | Mean reversion of variance | Per-slice calibration | Exact by construction | Flat ATM via $\xi_0(t)$ |

**Key theoretical differences:** Heston and rough vol are *models* (full dynamics); SABR is a *parameterization* (per-slice implied vol); local vol is a *representation* (deterministic vol function). This distinction drives all practical differences.

---

## 2. Empirical Evidence

### 2.1 Smile Fit Quality

- **Heston:** fits ATM and moderate skew well; struggles with short maturities (needs large $\rho$, $\sigma_v$) and far OTM wings. Gatheral (2006) documents the "Heston smile problem" — implied vol smile is too flat at short maturities.
- **SABR:** excellent per-slice fit by construction; the Hagan formula's asymptotic nature means error grows for long maturities/high $\nu$.
- **Local vol:** exact fit to input surface — zero calibration error on vanillas.
- **Rough vol:** best empirical fit to SPX smiles — reproduces the power-law skew $T^{H-1/2}$ and flat ATM term structure (Gatheral et al. 2018).

### 2.2 Calibration Stability

| Model | Stability | Ill-conditioning | Parameter drift |
|-------|-----------|------------------|-----------------|
| Heston | Moderate | $\kappa$ vs $\theta$ trade-off | Daily re-calibration varies |
| SABR | Poor at short expiry | $\rho$–$\nu$ near-collinearity | High per-slice variability |
| Local vol | Stable | Surface interpolation noise | Stable if surface smooth |
| Rough vol | Good | $H$ estimation noisy | Stable if $H$ fixed |

Obloj (2008) documents SABR's calibration instability for short expiries; Heston calibration is better conditioned but still requires regularization.

### 2.3 Forward Smile and Dynamics

- **Local vol fails badly:** implied forward volatilities mean-revert unrealistically (Bergomi 2005). Forward-starting options, cliquets, and forward variance swaps are mispriced.
- **Heston:** realistic forward smile dynamics ("sticky delta").
- **SABR:** no forward dynamics (per-slice only).
- **Rough vol:** realistic forward dynamics consistent with rough paths.

---

## 3. Regime Dependence

| Regime | Best performer | Why |
|--------|---------------|-----|
| Calm markets, tight spreads | Local vol / SABR | Fast, exact fit, no dynamics needed |
| Stress/crisis, steep skew | Rough vol / Heston | Captures vol-of-vol and correlation |
| Short-dated equity index | Rough vol | Power-law skew matches data |
| Long-dated rates | SABR / LMM | Market convention, backbone |
| Exotic desks (barriers, cliquets) | SLV (not in this shootout) or local vol + MC | Need vanilla consistency + dynamics |
| Real-time quoting | SABR or local vol | Speed critical |

---

## 4. Practitioner Consensus

- **Equity index (SPX):** rough vol is the research frontier; Heston remains the production standard for most desks; local vol used for exact vanilla fit + fast exotics (with awareness of dynamic flaws).
- **FX:** SABR is the market standard for smile quoting; Heston for full models.
- **Rates:** SABR (or SABR-LMM) dominates; local vol rarely used for rates.
- **Exotics:** SLV (stochastic-local vol) is the industry standard — combines exact vanilla fit with realistic dynamics; not in this shootout but worth noting.

---

## 5. Recommendation Matrix

| Use case | Primary choice | Fallback | Avoid |
|----------|---------------|----------|-------|
| Vanilla pricing, any asset | Local vol or SABR | Heston | — |
| Smile fitting, equity index | Rough vol (research) / Heston (production) | SABR | Local vol for dynamics |
| Smile fitting, FX | SABR | Heston | — |
| Forward-starting options | Heston / Rough vol | SLV | Local vol |
| Barrier/lookback exotics | SLV | Heston + MC | Local vol (wrong dynamics) |
| Variance swaps | Heston / Rough vol | Local vol | SABR (no dynamics) |
| Real-time risk | SABR / Local vol | Heston | Rough vol (too slow) |
| Term structure fitting | Heston / Rough vol | SABR per-slice | Local vol (per-slice only) |

**Bottom line:** no single model wins everywhere. Rough vol is the best *research* model for equity index; Heston is the best *production* model for general use; SABR is the best *quoting* model for FX/rates; local vol is the best *vanilla-fitting* model but has known dynamic flaws.

**Canonical references:** Heston (1993); Hagan et al. (2002); Dupire (1994); Gatheral–Jaisson–Rosenbaum (2018); Gatheral (2006); Bergomi (2005); Obloj (2008); Guyon & Henry-Labordère (2013).
