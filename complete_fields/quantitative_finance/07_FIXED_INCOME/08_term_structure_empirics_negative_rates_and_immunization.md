---
title: "08. Term Structure Empirics, Negative Rates, and Portfolio Immunization"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/08_term_structure_empirics_negative_rates_and_immunization.md
document_type: document
last_reviewed: 2026-11-30
---
# 08. Term Structure Empirics, Negative Rates, and Portfolio Immunization

## 8.1 Introduction

This chapter closes the fixed-income arc by connecting the machinery of Chapters 07.01–07.07 to empirical reality and portfolio practice. Three topics: (i) the **empirical properties of the term structure**—what yield curves actually do, the failure of the pure expectations hypothesis, and the factor structure (level–slope–curvature) that governs curve risk; (ii) **negative interest rates**—the post-2008 regime that broke classical model assumptions and forced new pricing conventions; and (iii) **bond portfolio immunization and ALM**—the classical solution to liability hedging, its extensions to non-parallel moves and cash-flow matching, and modern LDI practice.

**Canonical references.** Campbell, Lo & MacKinlay, *The Econometrics of Financial Markets* (term structure chapters); Fabozzi, *Bond Markets*; Tuckman & Serrat, Ch. 3, 9; Brigo & Mercurio; Litterman & Scheinkman, "Common Factors Affecting Bond Returns" (1991); Duffie & Kan, "A Yield-Factor Model of Interest Rates" (1996).

## 8.2 Empirical Properties of the Yield Curve

### 8.2.1 The expectations hypothesis and its failure

The **pure expectations hypothesis (PEH)** states that long-term yields equal expected average short rates: $y(t,T) = \frac{1}{T}\mathbb{E}_t\bigl[\int_t^T r_s ds\bigr]$. If true, no term premium exists and yield-curve shape purely forecasts rates. Empirically, PEH fails decisively:

- **Average upward slope**: long yields exceed average short rates by a persistent positive **term premium** (typically 50–150 bp for 10Y in the US).
- **Excess return predictability**: when the curve is steep, long bonds subsequently earn *positive* excess returns (they outperform rolling short rates); when flat/inverted, they underperform. This is the **yield-curve factor** of Campbell–Shiller and Fama–Bliss—bond excess returns are forecastable, violating PEH.
- **Time-varying risk premia**: the term premium varies countercyclically—high in recessions/crises (flight to quality), low in booms. This is why "the curve predicts recessions" (inverted curves precede downturns) — the inversion reflects expected rate cuts plus term-premium compression.

The modern decomposition (e.g., ACM term premium model, Kim–Wright):

$$y(t,T) = \underbrace{\frac{1}{T}\mathbb{E}_t\Bigl[\int_t^T r_s ds\Bigr]}_{\text{expected-rate component}} + \underbrace{TP(t,T)}_{\text{term premium}},$$

where $TP$ is estimated from no-arbitrage restrictions (affine models) or regression. For practitioners, the curve's slope is *not* a pure rate forecast; it conflates expectations and risk compensation.

### 8.2.2 Factor structure: level, slope, curvature

PCA of daily yield-curve changes (Litterman–Scheinkman 1991; subsequent work confirms stability across markets and decades) finds three factors explain >99% of variance:

1. **Level** (~80–85% of variance): parallel shift — all yields move together. Driven by monetary policy expectations and term premium.
2. **Slope** (~10–15%): short-end vs. long-end divergence — steepening/flattening. Driven by policy path vs. long-run expectations.
3. **Curvature** (~3–5%): belly vs. wings — butterfly moves. Driven by supply/demand at specific maturities, convexity effects.

Eigenvector shapes are remarkably stable: level ≈ uniform weights; slope ≈ short-end positive, long-end negative; curvature ≈ positive belly, negative wings. This factor structure justifies the three-factor Gaussian short-rate models (Chapter 07.04) and informs curve-scenario generation for ALM and XVA stress testing.

**Implication for risk**: a parallel-shift DV01 captures ~80% of rate risk; the remaining 20% requires slope/curvature buckets (KRD, Chapter 07.03) or factor-based scenarios. Hedging only parallel moves leaves significant residual risk in curve trades.

### 8.2.3 Mean reversion and stationarity

Short rates are strongly mean-reverting (half-life ~1–3 years for policy rates); the level factor is less stationary (permanent component ~random walk). This validates the Vasicek/CIR mean-reversion structure for short rates while explaining why long yields behave more like random walks — consistent with the expectations hypothesis holding better at long horizons. Cointegration between long and short rates (they cannot drift apart indefinitely) underlies the affine term-structure models' mean-reverting factor structure.

### 8.2.4 Empirical yield-curve shapes

Observed shapes and their typical drivers:

| Shape | Pattern | Typical cause |
|---|---|---|
| Normal/upward | Long > short | Growth expectations, positive term premium, easing expectations |
| Flat | Long ≈ short | Mid-cycle, policy transition, high term premium offset by cuts |
| Inverted | Long < short | Tight policy, expected cuts/recession, flight-to-quality |
| Humped | Mid > both ends | Policy tightening then expected cuts; also supply effects |
| Butterfly | Belly rich/cheap vs wings | Auction cycles, duration demand, convexity hedging flows |

The curve's predictive content for recessions (10Y–2Y or 10Y–3M inversion) operates through the expectations component: inversion means markets price rate cuts, which happen when growth falters. The term premium complicates the signal—post-2008, persistent low term premia made inversions rarer and more informative.

## 8.3 Negative Interest Rates

### 8.3.1 The regime

Negative policy rates were introduced by the ECB (deposit facility −0.40% to −0.50%, 2014–2022), SNB (−0.75%), BoJ (−0.10%), Riksbank, Danmarks Nationalbank, and others. Sovereign yields went deeply negative: German 10Y Bunds traded at −0.7%, Swiss 10Y at −1.0%, Japanese 10Y briefly negative. ~30% of global developed-market government debt traded at negative yields at the 2020 peak (~$18 trillion).

### 8.3.2 Consequences for bond mathematics

Chapter 07.01's formulas remain valid — discount factors $D>1$ for negative rates, prices can exceed undiscounted cash-flow sums, YTM can be negative. Specific implications:

- **Price-yield convexity unchanged**: bonds still gain when yields fall (more negative), lose when yields rise.
- **Yield conventions**: negative yields require care in compounding formulas; simple money-market yields can be negative; bond-equivalent yields can be negative.
- **Floors at zero**: many contracts and models assumed rates ≥0. Swaption/caplet Black models degenerate at zero; shifted-Black and Bachelier (Chapter 07.06) became standard.
- **Duration interpretation**: modified duration still measures price sensitivity; but "yield" as an internal rate can be negative, and some approximation formulas (e.g., current-yield-plus-amortization) break down.
- **Real-rate vs. nominal**: negative nominal yields with positive inflation expectations imply deeply negative real rates — unprecedented; linkers and TIPS became the hedge.

### 8.3.3 Consequences for term-structure models

- **Vasicek**: handles negative rates naturally (Gaussian); post-2008 its "limitation" became a feature.
- **CIR/Hull–White**: CIR's $\sqrt r$ breaks at $r<0$ — unusable in negative regimes without shifting; Hull–White handles it fine (Gaussian).
- **LMM**: lognormal forward rates can't go negative — shifted-LMM or Bachelier-LMM needed. Market practice moved to displaced-diffusion (shift $\theta$) or normal models.
- **HJM with Gaussian volatility**: handles negatives natively; preferred for exotics in negative-rate currencies (EUR, CHF, JPY).

### 8.3.4 Economic implications and policy debate

Negative rates transmit through: (i) bank margin compression (deposit rates floored at zero while assets yield negative — the "reversal rate" where further cuts are contractionary); (ii) pension/insurer duration demand pushing yields lower (reach-for-yield); (iii) currency depreciation pressure; (iv) potential cash-hoarding and financial-stability concerns. The ECB eventually exited negative rates (2022–23); the episode demonstrated that the zero lower bound is a policy choice, not a mathematical necessity — but also that deeply negative rates strain bank-based financial systems.

### 8.3.5 Practical portfolio implications

- **Cash and reserves**: negative deposit rates impose costs on cash; institutions moved to central-bank reserves, short-duration paper, or foreign-currency deposits.
- **Liability hedging**: pension funds facing negative discount rates saw liabilities explode; LDI demand for long bonds intensified, pushing yields further negative (self-reinforcing).
- **Hedging**: payer swaptions (right to pay fixed) became extraordinarily valuable; receivers near-worthless. Option-adjusted frameworks essential.

## 8.4 Bond Portfolio Immunization

### 8.4.1 The immunization problem

A liability stream $L(t)$ (pension obligations, insurance claims, fixed coupons) must be funded by an asset portfolio. Immunization seeks portfolio value $V_A$ and interest-rate sensitivity matching the liability so that $V_A - V_L$ is locally insensitive to yield changes. Classical conditions (Redington 1952):

$$V_A = V_L, \qquad D_A = D_L, \qquad C_A \ge C_L,$$

where durations and convexities are measured against the liability's horizon. The first condition ensures current funding; the second immunizes against small parallel yield changes; the third ensures the surplus is protected for large moves (positive convexity assets cushion losses).

### 8.4.2 Derivation

Let surplus $S = V_A - V_L$. For a parallel yield change $\Delta y$:

$$\Delta S \approx -(D_A V_A - D_L V_L)\Delta y + \tfrac12 (C_A V_A - C_L V_L)(\Delta y)^2.$$

With $V_A = V_L = V$ and $D_A = D_L = D$: first-order term vanishes. Second-order: surplus change $\approx \tfrac12 V(C_A - C_L)(\Delta y)^2 \ge 0$ if $C_A \ge C_L$. Immunization holds for *any* size of parallel move when convexity is matched — the surplus is a locally quadratic function of $\Delta y$ with minimum at zero.

### 8.4.3 Immunization under non-parallel moves

Real yield curves don't move in parallel. Multi-bucket immunization uses key-rate durations (Chapter 07.03): match $KRD_k$ of assets to liabilities at each vertex $k$:

$$\sum_j V_j KRD_{j,k} = V_L KRD_{L,k}, \quad \forall k.$$

This is a linear system solvable with enough instruments (bonds of different maturities, swaps, futures). Alternatively, **cash-flow matching** eliminates rate risk entirely: construct a portfolio whose cash flows replicate liability cash flows exactly (or dominate them). Cash-flow matching is bulletproof but capital-inefficient (requires many instruments and overfunding for uncertain liabilities); duration immunization is capital-efficient but model-dependent.

### 8.4.4 Duration gap and surplus risk

For institutions with both assets and liabilities (banks, insurers, pension funds), the **duration gap** $D_A - D_L$ (weighted by values) measures net rate exposure. ALM practice:

- **Surplus-at-risk (SaR)**: distribution of $V_A - V_L$ under rate scenarios; limit via duration gap and convexity gap.
- **Hedge ratio**: regression-based $h = \mathrm{Cov}(\Delta V_L, \Delta V_A)/\mathrm{Var}(\Delta V_A)$ for the hedge instrument; minimizes variance of surplus changes.
- **LDI (liability-driven investment)**: pension funds' framework combining duration matching, inflation hedging (linkers, Chapter 07.07), and solvency-ratio optimization under regulatory constraints (UK funding codes, EU IORP).

### 8.4.5 Worked example: Redington immunization

Liability: $\$100$mm payable in 10 years (zero-coupon-like). Assets: two bonds — Bond A: 5Y, $D=4.5$, $C=22$; Bond B: 20Y, $D=12$, $C=160$. Solve for weights $w, 1-w$ (values) such that $D_A = 10$ (liability duration) and check convexity:

$$4.5w + 12(1-w) = 10 \Rightarrow w = 2/7.5 = 0.267, \quad 1-w = 0.733.$$

$C_A = 0.267\times22 + 0.733\times160 = 5.87 + 117.3 = 123.2 > C_L$? Liability convexity for 10Y zero $= 100$. $C_A = 123 > 100$ — convexity condition satisfied. Immunized: small yield changes produce zero first-order surplus change; large moves produce positive surplus (assets gain more than liabilities lose, or lose less).

### 8.4.6 Immunization drift and rebalancing

Immunization is not permanent: as time passes, durations drift (assets and liabilities age differently), cash flows are received, and the yield curve reshapes. Practical immunization requires periodic rebalancing (typically quarterly for pension LDI). The **immunization drift** — duration mismatch growing over time — is a known risk; cash-flow matching avoids it but at higher cost.

### 8.4.7 Extensions: contingent immunization

When full immunization is too expensive (e.g., low yields make long-bond convexity costly), **contingent immunization** allows a risk budget: hold an active portfolio while surplus stays above a floor; immunize only when the floor is threatened. This is mean-variance ALM territory — optimize expected return subject to surplus-at-risk constraints.

## 8.5 Summary

The term structure's empirical regularities — three-factor dominance, upward-sloping average with time-varying term premium, mean-reverting short rates — validate the affine and Gaussian models of Chapters 07.04–07.05 while warning that curve slope is not a pure forecast. Negative rates broke lognormal assumptions, elevated Gaussian/Bachelier models, and created unprecedented ALM challenges. Portfolio immunization — duration matching, convexity protection, multi-bucket KRD hedging, and cash-flow matching — remains the classical framework for liability hedging, extended in practice by LDI, surplus-at-risk optimization, and contingent strategies. This completes the fixed-income division; the credit-risk division (08) and counterparty/XVA division (09) extend these discounting and risk concepts to defaultable counterparties.
