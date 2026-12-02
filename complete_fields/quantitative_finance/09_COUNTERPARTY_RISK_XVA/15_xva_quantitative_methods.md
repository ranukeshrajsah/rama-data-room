---
title: "15. XVA Quantitative Methods: Simulation, Calibration, and Sensitivity Computation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/15_xva_quantitative_methods.md
document_type: document
last_reviewed: 2026-11-30
---
# 15. XVA Quantitative Methods: Simulation, Calibration, and Sensitivity Computation

## 15.1 Introduction

This chapter develops the quantitative machinery behind production XVA systems: the exposure simulation engine in detail (market factor models, trade revaluation, regression-based exposure), the credit curve calibration (CDS bootstrap, hazard rates), the XVA formulas and their numerical implementation, wrong-way risk copulas, algorithmic differentiation for sensitivities, and the validation framework. It is the quantitative companion to the conceptual chapters 09.02–09.14.

**Canonical references.. Gregory, *Counterparty Credit Risk*; Pykhtin (2010); Canabarro et al. (2003); Brigo & Mercurio on interest rate models; Hull on options; O'Kane on credit models; algorithmic differentiation literature (Giles & Glasserman 2006); ISDA SIMM technical documentation.

## 15.1 The Exposure Simulation Engine

### 15.1.1 Market factor models

The exposure engine simulates risk-neutral paths of market factors. The choice of model affects both accuracy and speed:

**Interest rates**: the workhorse is the **Hull–White one-factor model**:

$$
dr(t) = \big(\theta(t) - a\,r(t)\big)\,dt + \sigma\,dW(t),
$$

where $a$ is mean reversion, $\sigma$ volatility, and $\theta(t)$ is chosen to fit the initial yield curve. The model is Gaussian — tractable, with analytic bond prices. For multi-factor exposure, the **G2++ model** adds a second factor for curve shape.

**FX**: geometric Brownian motion $dS/S = r_d\,dt - r_f\,dt + \sigma\,dW$ — or stochastic volatility (Heston, SABR) for options books.

**Equity**: similar GBM or local/stochastic vol for options.

**Commodity**: typically multi-factor (short-term deviation + long-term level) or one-factor with seasonality.

**Credit**: for CVA, counterparty credit is not usually simulated jointly with market factors unless wrong-way risk is modeled — see §15.4.

### 15.1.2 The simulation grid

Exposure is computed on a discrete grid $0 = t_0 < t_1 < \dots < t_n = T$. Design choices:

- **Finer near cash flows**: dates just before/after large cash flows capture exposure spikes.
- **Coarser far out**: quarterly or annual beyond 5Y for most books.
- **Margin dates**: for margined books, exposure is computed at margin dates and over the MPOR.

A typical grid for a 10Y swap book: monthly for years 1–2, quarterly for years 3–10, plus exact cash-flow dates. ~60–100 dates per path.

### 15.1.3 Trade revaluation

At each grid date and path, every trade in the netting set is revalued under the simulated market state. For a swap book, this means discounting future cash flows at the simulated curve. For exotic products, full revaluation may be expensive — hence regression (§15.5).

**Worked revaluation**: a 10Y payer swap, notional $100$mm, fixed 3%, annual. At year 5 on a path where the 5Y rate is 4% (up from 3%): the remaining 5Y swap value ≈ annuity × (swap rate − fixed) ≈ 4.3 × (4% − 3%) × $100$mm ≈ $4.3$mm — the payer loses when rates rise (they pay fixed 3% but receive floating which is now 4%... wait — payer swap pays fixed, receives floating: if rates rise to 4%, receiving 4% floating vs paying 3% fixed → positive value ~$4$mm). The sign convention matters: positive value = asset to us.


## 15.2 Credit Curve Calibration

### 15.2.1 The survival curve

The counterparty survival curve $Q(t) = \mathbb{P}(\tau > t)$ is bootstrapped from market instruments:

- **CDS spreads**: the primary source for liquid names.
- **Bond yields**: for names without CDS, bond spreads over risk-free approximate credit spreads.
- **CDS indices**: for sector/systematic exposure.
- **Recovery assumption**: typically 40% senior unsecured, 20–25% subordinated.

### 15.2.2 The bootstrap

Given CDS spreads $s_i$ at maturities $T_i$, bootstrap piecewise-constant hazard rates $\lambda_i$:

$$
Q(T_i) = \exp\left(-\sum_{j \le i} \lambda_j \Delta_j\right),
$$

where $\Delta_j = T_j - T_{j-1}$. For each CDS maturity, solve for $\lambda_i$ such that the CDS par spread matches the market spread:

$$
s_i = \frac{\mathrm{LGD} \sum_j D(t_j)\, Q(t_{j-1}) \lambda_j \Delta_j}{\sum_j D(t_j)\, Q(t_j) \Delta t_j}.

$$

This is solved iteratively from shortest to longest maturity.

### 15.2.3 Hazard rate dynamics

For wrong-way risk and wrong-way CVA, the hazard rate may be stochastic:

$$
\lambda_C(t) = \lambda_0(t) \exp\big(\beta Z(t) + \sigma_C W_C(t)\big),
$$

where $Z(t)$ is a market factor (the WWR driver) and $W_C$ idiosyncratic. Calibrate $\beta$ to historical CDS-market factor correlation or expert judgment.

## 15.3 The XVA Formulas: Numerical Implementation

### 15.3.1 CVA discretization

The continuous CVA integral:

$$
\mathrm{CVA} = \mathrm{LGD}_C \int_0^T \mathbb{E}\big[D(0,u)\, E(u)\, \lambda_C(u) Q_C(u)\big]\, du
$$

is discretized on the exposure grid:

$$
\mathrm{CVA} \approx \mathrm{LGD}_C \sum_i D(0,t_i)\, \mathrm{EE}(t_i)\, \lambda_C(t_i) Q_C(t_i)\, \Delta t_i.
$$

With piecewise-constant hazard, $\lambda_C Q_C = -dQ/dt$, recovering the survival-probability form of Chapter 09.02.

### 15.3.2 The bilateral version

For bilateral CVA/DVA, each path requires first-default allocation:

1. Sample $\tau_C$ from $Q_C$, $\tau_B$ from $Q_B$ per path.
2. If $\tau_C < \tau_B$: CVA contribution at $\tau_C$.
3. If $\tau_B < \tau_C$: DVA contribution at $\tau_B$.

With independent defaults, the analytic competing-risks weighting (§09.03) avoids explicit sampling:

$$
\mathbb{P}(\tau_C \in du, \tau_C < \tau_B) = \frac{\lambda_C Q_C Q_B}{\lambda_C + \lambda_B}\, du \cdot (\lambda_C + \lambda_B)\cdots
$$

More precisely, for small $du$: the density of $\tau_C$ being first is $\lambda_C(u) Q_C(u) Q_B(u)\,du$ — the joint survival times the counterparty intensity.

### 15.3.3 FVA/MVA/KVA numerics

FVA uses the unsecured exposure profile $B(t) = V(t) - C(t)$:

$$
\mathrm{FVA} = \sum_i D(0,t_i)\, s_F(t_i)\, \mathbb{E}[B(t_i)]\, \Delta t_i.
$$

MVA uses the IM profile $I(t)$ (from SIMM or margin model):

$$
\mathrm{MVA} = \sum_i D(0,t_i)\, s_F(t_i)\, \mathbb{E}[I(t_i)]\, \Delta t_i.
$$

KVA uses the capital profile $K(t)$ (from SA-CCR/IMM capital engine):

$$
\mathrm{KVA} = \sum_i D(0,t_i)\, s_K(t_i)\, \mathbb{E}[K(t_i)]\, \Delta t_i.
$$

## 15.4 Wrong-Way Risk Copulas

### 15.4.1 The Gaussian copula approach

Model the joint default/exposure distribution with a Gaussian copula:

$$
X_C = \sqrt{\rho}\, Z + \sqrt{1-\rho}\, \epsilon_C, \quad X_M = \sqrt{\rho}\, Z + \sqrt{1-\rho}\, \epsilon_M,
$$

where $X_C$ drives counterparty default and $X_M$ drives market factors. The correlation $\rho$ controls WWR strength.

### 15.4.2 Calibration

Calibrate $\rho$ to:

- **Historical correlation**: between the counterparty's CDS spread changes and the market factor.
- **Stress correlation**: crisis-period correlation (typically higher).
- **Expert judgment**: for names with no history.

### 15.4.3 Alternative copulas

- **t-copula**: fat tails — better for extreme co-movement.
- **Clayton copula**: lower-tail dependence — defaults cluster in bad times.
- **Dynamic copulas**: time-varying correlation.

## 15.5 Regression-Based Exposure (LSM)

### 15.5.1 The method

For large books, full revaluation is prohibitive. The LSM approach:

1. At each grid date $t_i$, simulate $N$ market states.
2. Revalue exactly on a **subset** of paths (e.g., 500 of 50,000).
3. Fit regression: $\hat{V}(t_i) = \sum_k \beta_k(t_i) \phi_k(X(t_i))$.
4. Apply $\hat{V}$ to all paths for exposure.

### 15.5.2 Basis functions

The basis $\phi_k$ must capture the exposure's dependence on market factors:

- **Rates books**: polynomials in the short rate and key swap rates.
- **FX books**: powers of the FX rate.
- **Equity books**: powers of the equity index.
- **Multi-asset**: tensor products or PCA factors.

Typical: 10–50 basis functions per date — enough for R² > 0.95.

### 15.5.3 Validation

The regression must be validated:

- **Out-of-sample testing**: hold out paths, check prediction accuracy.
- **Bump testing**: compare regression EE vs. full revaluation EE on a sample.
- **Greeks**: regression must produce accurate sensitivities for hedging.

## 15.6 Algorithmic Differentiation (AAD)

### 15.6.1 The problem

Bump-and-revalue for XVA sensitivities is expensive: each sensitivity requires a full XVA recomputation. For a book with 100 sensitivities and 10,000 paths, that's 1M XVA evaluations.

### 15.6.2 The AAD solution

AAD computes exact derivatives alongside the primal computation — the cost is ~2–3× the primal, giving ALL sensitivities at once. Implementation:

- **Tape-based AAD**: record the computation on a tape, then reverse-mode differentiate.
- **Source transformation**: compiler transforms the code to compute derivatives.
- **Operator overloading**: dual numbers carry derivative information.

### 15.6.3 Application to XVA

AAD is applied to:

- **Exposure**: sensitivities of EE to market factors.
- **CVA**: sensitivities to credit spreads, exposure, LGD.
- **FVA/MVA/KVA**: sensitivities to funding/capital inputs.

This gives the XVA Greeks needed for hedging — Chapter 09.13.

## 15.7 Validation and Backtesting

### 15.7.1 Exposure validation

- **Benchmark**: compare EE profiles against full revaluation on a sample.
- **Convergence**: check EE stabilizes as $N$ increases.
- **Plausibility**: EE should be positive, smooth, and consistent with trade economics.

### 15.7.2 XVA validation

- **CVA**: compare against analytic approximations for simple trades.
- **DVA**: verify bilateral formulas against simulation.
- **FVA/MVA/KVA**: verify against simplified calculations.

### 15.7.3 Backtesting

XVA is backtested against realized outcomes:

- **CVA**: predicted CVA vs. realized counterparty losses.
- **Exposure**: predicted EE vs. actual MTM movements.
- **Hedge effectiveness**: predicted hedge P&L vs. actual.

Backtesting is required under SR 11-7 model risk management.

## 15.8 Worked Example: CVA Sensitivity Computation

**Setup**: $100$mm 10Y swap, counterparty CDS 200bp, LGD 60%. CVA ≈ $1.1$mm.

**CVA spread sensitivity**: bump counterparty CDS by +10bp, recompute CVA:

- CDS 200→210bp: hazard $\lambda$ rises ~5% → CVA rises ~5% → $\Delta$CVA ≈ $55$k.
- Sensitivity ≈ $5{,}500 per bp of CDS spread.

**Hedge ratio**: CDS PV01 for $100$mm 5Y ≈ $40$k per bp... for 10Y ≈ $80$k per bp. Hedge notional = $5{,}500 / 80{,}000 × 100$mm... more precisely, the CDS hedge notional = CVA sensitivity / CDS spread duration.

With AAD, this computation is exact and fast — all sensitivities in one pass.

## 15.9 Summary

- **Exposure engine**: simulate market factors (Hull–White for rates, GBM for FX/equity), revalue trades on grid, aggregate EE/PE.
- **Credit calibration**: bootstrap hazard rates from CDS spreads; piecewise-constant hazards.
- **XVA formulas**: discretized integrals over exposure grid; bilateral via first-default allocation or competing-risks weighting.
- **WWR copulas**: Gaussian/t-copula linking credit intensity to market factors; calibrated to historical/stress correlation.
- **LSM regression**: revalue subset, fit basis functions, apply to all paths — the speed solution.
- **AAD**: exact sensitivities at ~2–3× primal cost — the modern standard.
- **Validation**: benchmark against full revaluation, backtest against realized outcomes, SR 11-7 compliance.
