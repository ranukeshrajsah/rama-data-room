---
title: "04. Exposure Modeling: EE, PE, EPE Profiles and the Monte Carlo Engine"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/04_exposure_modeling_ee_pe_epe.md
document_type: document
last_reviewed: 2026-11-30
---
# 04. Exposure Modeling: EE, PE, EPE Profiles and the Monte Carlo Engine

## 4.1 Introduction

Every XVA, every CCR capital number, and every counterparty limit depends on the **exposure profile** — the distribution of the future value of the derivatives portfolio with a given counterparty. This chapter develops the standard machinery: the definitions of expected exposure (EE), percentiles (PE), and expected positive exposure (EPE), the Monte Carlo simulation framework that produces them, and the numerical techniques that make the computation tractable at portfolio scale.

**Canonical references.** Gregory, *Counterparty Credit Risk*; Canabarro, Picouet & Wilde (2003), "The analysis of counterparty risk"; Pykhtin (2010); Gregory & Lickert on exposure modeling; BCBS *Application of Basel II to trading activities* (2009).

## 4.2 Definitions

Let $V(t)$ denote the value of the netting set to the bank at time $t$ (positive = asset). The **exposure** is

$$
E(t) = \max(V(t), 0).
$$

The key exposure statistics are:

- **Expected exposure (EE)**: $\mathrm{EE}(t) = \mathbb{E}[\max(V(t),0)]$ — the mean of the exposure distribution. This is the quantity that enters CVA.
- **Expected positive exposure (EPE)**: the time-average of EE, $\mathrm{EPE} = \frac{1}{T}\int_0^T \mathrm{EE}(t)\,dt$ — used in some capital and limit contexts.
- **Percentile exposure (PE)**: $\mathrm{PE}_\alpha(t) = \inf\{x : \mathbb{P}(E(t) \le x) \ge \alpha\}$ — e.g., PE95, PE99. Used for limits and stress.
- **Effective expected positive exposure (EEPE)**: the non-decreasing envelope of EPE, used in Basel II IMM: $\mathrm{EEPE}(t_k) = \max_{s \le t_k} \mathrm{EPE}(s)$. Prevents capital arbitrage from exposure profiles that decline.
- **Expected negative exposure (ENE)**: $\mathbb{E}[\max(-V(t),0)]$ — relevant for DVA and for collateral funding.

### 4.2.1 Why EE, not EPE, for CVA

CVA weights EE by default probability and discount factor at each time — it needs the *profile* $\mathrm{EE}(t)$, not the scalar EPE. EPE is used for quick capital estimates and limit sizing.

## 4.3 The Monte Carlo Framework

### 4.3.1 Market factor simulation

The exposure $V(t)$ depends on market factors $X(t)$ — interest rates, FX, equity, commodity, credit. The standard approach simulates risk-neutral paths of $X(t)$ under the pricing measure:

$$
X(t) = X_0 \exp\left(\int_0^t \mu(s)\,ds + \int_0^t \sigma(s)\,dW(s)\right)
$$

(or the appropriate multi-factor / term-structure dynamics). For each path $n = 1,\dots,N$:

1. Simulate market factors at each exposure grid date $t_i$.
2. Revalue the *entire* netting set $V_n(t_i)$ at each date — this is the expensive step.
3. Record $E_n(t_i) = \max(V_n(t_i), 0)$.

The EE profile is the cross-path average:

$$
\mathrm{EE}(t_i) = \frac{1}{N}\sum_{n=1}^N \max(V_n(t_i), 0).
$$

### 4.3.2 Exposure grid

The valuation dates $t_i$ are typically monthly or quarterly out to the longest-dated trade (up to 30Y for some rates). Finer grids improve accuracy near cash-flow dates but multiply revaluation cost. A common compromise: monthly for the first 2 years, quarterly thereafter, with exact cash-flow dates included.

### 4.3.3 Variance reduction

Raw Monte Carlo convergence is $O(N^{-1/2})$ — to halve the error, quadruple $N$. Standard variance-reduction techniques:

- **Antithetic variates**: for each path with Brownian increments $dW$, also simulate $-dW$. Reduces variance ~2× for monotone payoffs, cheap.
- **Control variates**: use an analytic proxy (e.g., a European option on the portfolio or a simplified exposure) correlated with the true exposure; subtract its known mean.
- **Quasi-Monte Carlo (QMC)**: low-discrepancy sequences (Sobol) give $O(N^{-1}\log^d N)$ convergence in moderate dimensions — very effective for exposure.
- **Stratified sampling**: stratify on key factors (e.g., terminal rate level).

For a 10,000-trade book, a full revaluation at every grid date is prohibitive; production systems use **regression-based exposure** (see §4.5).

## 4.4 Path Generation: Interest Rates and Beyond

### 4.4.1 Short-rate models

For rates exposure, the dominant models are:

- **Hull–White / G2++**: Gaussian short-rate $dr = (\theta(t) - a r)dt + \sigma dW$ — analytic, tractable, standard for exposure.
- **LMM / SABR-LIBOR / LIBOR Market Model**: simulate the full forward curve; more realistic for exotics.
- **Cheyette / quasi-Gaussian**: term-structure consistent.

For CVA purposes, what matters is the *distribution* of future values, not the exact dynamics — a well-calibrated Hull–White with appropriate volatility and mean reversion captures the bulk of rates exposure.

### 4.4.2 Multi-asset and wrong-way factors

Real portfolios span rates, FX, equity, commodity. Each factor has its own dynamics and correlation matrix. For wrong-way risk (Chapter 09.08), the *correlation between market factors and the counterparty's credit* is added — either by simulating credit as a function of the market factors or by post-hoc adjustment.

### 4.4.3 The "exposure horizon" problem

The exposure at time $t$ depends on the *remaining* trades — as time passes, trades mature and the portfolio shrinks. The simulation must model **trade aging**: at each grid date, only trades with maturity $> t$ contribute. This is automatic if the revaluation engine knows the trade's cash-flow schedule.

## 4.5 Regression-Based Exposure (The LSM Approach)

For large books, full revaluation at every path × date is too slow. The standard acceleration is **least-squares Monte Carlo (LSM)** for exposure — analogous to the Longstaff–Schwartz method for American options:

1. At each grid date $t_i$, simulate $N$ market states but revalue only a **subset** of paths (e.g., 5–10%) exactly.
2. Fit a regression of $V(t_i)$ on basis functions of the market state: $\hat{V}(t_i) = \sum_k \beta_k(t_i) \phi_k(X(t_i))$, where $\phi_k$ are polynomials/splines of the key factors.
3. Use the fitted $\hat{V}$ to estimate exposure on all $N$ paths at $t_i$.

This reduces revaluations from $N \times \text{dates}$ to $(\text{subset}) \times \text{dates} + N \times \text{dates}$ (cheap regression evaluations). Accuracy depends on the basis richness; typical R² > 0.95 for rates books.

An alternative is **bump-and-revalue with sensitivities**: precompute delta/gamma per trade and approximate $V(t_i)$ by Taylor expansion around the base scenario — fast but less accurate for large moves.

## 4.6 The EE Profile Shape

### 4.6.1 Typical shapes

- **Amortizing / short-dated**: EE rises then falls as trades mature — peaks at mid-life.
- **Bullet / long-dated**: EE rises monotonically to maturity for a single swap (exposure grows with time for at-the-money swaps).
- **With collateral**: VM reduces EE to near zero *current* exposure but PE over the margin period of risk (MPOR ~10 days) remains — see Chapter 09.05.
- **With netting**: EE of a netting set is much lower than the sum of individual trade EEs.

### 4.6.2 EE vs. PE

EE is the mean; PE99 is the 99th percentile — typically 3–5× EE for a diversified book. PE drives stress capital and wrong-way buffers; EE drives CVA.

## 4.7 From Exposure to CVA

Once $\mathrm{EE}(t_i)$ is computed, CVA follows the survival-probability formula of Chapter 09.02:

$$
\mathrm{CVA} = \mathrm{LGD}_C \sum_i D(t_i)\, \mathrm{EE}(t_i)\, (Q_C(t_{i-1}) - Q_C(t_i)).
$$

The counterparty survival curve $Q_C$ is bootstrapped from CDS spreads or bond yields. The joint simulation of market factors and defaults (for wrong-way) is deferred to Chapter 09.08.

## 4.8 Worked Example: 10Y Payer Swap EE Profile

**Setup.** Bank pays fixed 3% on $100$mm 10Y annual swap, receives 6M Libor/SOFR flat. Simulate Hull–White rates with $a = 0.05$, $\sigma = 0.01$, 10,000 paths, quarterly grid.

**Qualitative EE profile** (typical for ATM payer swap):

| Year | 1 | 2 | 3 | 5 | 7 | 10 |
|---|---|---|---|---|---|---|
| EE ($10^6$) | 0.9 | 1.8 | 2.6 | 3.8 | 4.5 | 5.2 |

EE grows roughly with $\sqrt{t}$ (diffusion) times remaining maturity — for a swap, exposure scales with annuity × rate vol. PE99 at year 5 ≈ $3.8 \times 3.5 \approx 13$mm.

**CVA plug-in** (counterparty CDS 200bp, LGD 60%, flat discount ~4%):

$$
\mathrm{CVA} \approx 0.6 \sum_i D(t_i)\, \mathrm{EE}(t_i)\, \lambda e^{-\lambda t_i},\quad \lambda = 0.02/0.6 = 0.0333.
$$

Summing gives CVA ≈ $0.6 \times 0.0333 \times \sum D\cdot EE \approx 0.02 \times 55 \approx 1.1$mm — about 110bp of notional over 10Y. This is the *unilateral, no-collateral* CVA; with daily VM the effective EE collapses to MPOR exposure (~10-day) and CVA drops by an order of magnitude — Chapter 09.05.

## 4.9 Practical Considerations

- **Trade aging and netting sets**: exposure must be computed per netting set, then aggregated. Cross-netting (e.g., a rates netting set and an FX netting set under one ISDA) requires joint simulation of the combined value.
- **Collateral in exposure**: VM makes $V \approx 0$ at each margin date, but between dates (MPOR) exposure builds. Chapter 09.05 develops the collateralized exposure model.
- **Wrong-way risk**: if exposure correlates with counterparty credit, EE must be computed jointly with the credit factor — Chapter 09.08.
- **Model risk**: the exposure distribution is only as good as the market model; wrong volatility or correlation assumptions bias CVA and capital. SR 11-7 model-risk governance applies.
- **Performance**: a production exposure engine must revalue millions of trade-scenarios per day; the LSM/regression approach and GPU/parallelization are standard.

## 4.10 Summary

Exposure modeling converts a derivatives book into a time-indexed distribution of future values:

- $\mathrm{EE}(t) = \mathbb{E}[\max(V(t),0)]$ feeds CVA; PE feeds limits and stress.
- Monte Carlo over market-factor paths, with revaluation at each grid date, is the workhorse.
- Variance reduction (antithetic, control variates, QMC) and LSM regression make it tractable.
- Collateral, netting, wrong-way risk, and trade aging all modify the profile.
- The exposure profile is the single most important input to XVA, capital, and limit systems — its accuracy dominates the accuracy of everything downstream.
