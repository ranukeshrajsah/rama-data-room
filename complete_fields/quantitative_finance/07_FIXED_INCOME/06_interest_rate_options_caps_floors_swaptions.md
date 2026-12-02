---
title: "06. Interest-Rate Options: Caps, Floors, Swaptions, and Exotic Structures"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/06_interest_rate_options_caps_floors_swaptions.md
document_type: document
last_reviewed: 2026-11-30
---
# 06. Interest-Rate Options: Caps, Floors, Swaptions, and Exotic Structures

## 6.1 Introduction

Interest-rate options are the vanilla layer of rates derivatives: caps and floors on floating rates, European and Bermudan swaptions on fixed-for-floating swaps, and the exotic structures (ratchets, range accruals, callable floaters, cancelable swaps) built from them. This chapter develops pricing under the Black model and under the term-structure models of Chapters 07.04–07.05, the calibration problem (caplet vols vs. swaption vols), early-exercise numerics for Bermudans, and the model-risk issues that dominate production desks. Embedded bond options (callable/putable bonds) and prepayment options in MBS are treated in Chapter 07.07.

**Canonical references.** Hull, Ch. 31–35; Brigo & Mercurio, Ch. 6–7; Andersen & Piterbarg, Vol. I, Ch. 9–12; Rebonato, *Interest-Rate Option Models*.

## 6.2 Caps, Floors, and Collars

### 6.2.1 Definitions

A **cap** is a portfolio of caplets: the holder receives $\max(L_i - K, 0)$ on each period $i$ where $L_i$ is the simply-compounded forward rate for $[T_{i-1},T_i]$. A **floor** pays $\max(K - L_i, 0)$; a **collar** is long a cap and short a floor (or vice versa) to reduce premium. Caps on LIBOR/SOFR are the market's standard instrument for hedging floating-rate liabilities.

Caplet payoff at $T_i$: $N\alpha_i\max(L_i(T_{i-1}) - K, 0)$. Under the $T_i$-forward measure, $L_i(T_{i-1})$ is lognormal with volatility $\sigma_i$ accumulated to expiry:

$$C_i = N\alpha_i P(0,T_i)\left[L_i(0)\Phi(d_1) - K\Phi(d_2)\right], \quad d_{1,2} = \frac{\ln(L_i(0)/K)\pm \frac12 v_i^2}{v_i},$$

with $v_i^2 = \int_0^{T_{i-1}}\sigma_i^2(s)\,ds$ the total variance to expiry. Floorlet is the put: $F_i = N\alpha_i P(0,T_i)[K\Phi(-d_2) - L_i(0)\Phi(-d_1)]$. Put-call parity for caplets: $C_i - F_i = N\alpha_i P(0,T_i)(L_i(0) - K)$.

### 6.2.2 Cap volatility conventions

Market quotes cap prices/floors via **flat volatilities**: a single Black vol $\sigma$ applied to all caplets regardless of expiry (or "strip" vols per caplet). Bootstrapping cap vols: cap prices for successive maturities are stripped to caplet vols via

$$C_{caplet}(T_n) = \frac{\text{Cap}(T_n) - \text{Cap}(T_{n-1})}{N\alpha_n P(0,T_n)} \cdot (\text{adjust}),$$

i.e., the marginal cap value implies the $n$-th caplet's Black vol given all earlier caplets. The result is the **caplet vol term structure**, the primary input for LMM calibration.

### 6.2.3 Worked example

Cap on 3M SOFR, 1Y expiry, quarterly caplets, strike 4.00%, flat vol 45%, OIS discount curve flat 4.00%. Caplet $i$: $L_i=0.04$, $K=0.04$ (ATM), $\alpha_i=0.25$, $P_i\approx e^{-0.04t_i}$. For first caplet ($T_{i-1}=0.25$, $v=0.45\sqrt{0.25}=0.225$): $d_{1,2}=\pm0.1125$; $\Phi(d_1)-\Phi(d_2) = 2\phi(0)\times0.1125\approx0.0897$. Caplet $= N\times0.25\times0.98\times0.04\times0.0897 = N\times0.000879$. Summing four roughly-equal caplets: cap $\approx 0.35\%$ of notional. A 100bp rate rally pays approximately $N\times\sum\alpha_i\times(\text{rate move})\approx N\times1.0\times1\%=1\%$ — caps provide positive convexity vs. the linear swap.








## 6.3 Swaptions

### 6.3.1 European swaptions

A payer swaption gives the right to enter a pay-fixed/receive-float swap at strike $K$. Payoff at expiry $T$:

$$V(T) = A(T)\max\bigl(S_{swap}(T) - K, 0\bigr), \quad A(T) = \sum_{j=1}^{n}\alpha_j P(T,T_j),$$

where $S_{swap}(T)$ is the par swap rate at expiry. Price:

$$V_0 = A(0)\left[S_{swap}(0)\Phi(d_1) - K\Phi(d_2)\right], \quad d_{1,2} = \frac{\ln(S_{swap}(0)/K)\pm\frac12\sigma_{sw}^2 T}{\sigma_{sw}\sqrt{T}},$$

with $S_{swap}(0) = (P(0,T_0)-P(0,T_n))/A(0)$. This is Black's formula on the forward swap rate with annuity numéraire — the market standard. Receiver swaptions are puts.

### 6.3.2 The swaption volatility matrix

Market quotes swaptions across expiries (1M–30Y) and tails (1Y–30Y into-the-money offsets). The matrix reveals the volatility smile/skew in rates: low strikes trade at higher vol (rates have a floor effect historically; post-2008 the smile inverted). LMM must reproduce this matrix through its correlation structure — caplet vols alone cannot; the famous **correlation problem** of the market model.

### 6.3.3 Swaption pricing under term-structure models

- **Hull–White / Gaussian HJM**: Jamshidian decomposition — a European swaption equals a portfolio of options on ZCBs with strikes determined by the exercise boundary $r^*$. Exact and fast.
- **LMM**: approximate lognormal swap rate via freezing/moment matching; Monte Carlo for exactness.
- **Cheyette / multi-factor Gaussian**: Jamshidian extends; multi-factor models capture the swaption smile better than 1-factor.

### 6.3.4 Bermudan swaptions

The holder may exercise into the swap on any of several future dates (typically co-terminal with the swap start). Early exercise is optimal when rates have fallen enough; the option value exceeds European because of multiple exercise opportunities. Pricing methods:

1. **Longstaff–Schwartz least-squares Monte Carlo**: simulate rate paths, at each exercise date regress continuation value on state variables (swap rate, time), exercise if intrinsic > estimated continuation. Converges slowly; needs many paths (100k+) and careful basis-function choice.
2. **Andersen's (1999) approximation**: for Gaussian models, approximate the exercise boundary as linear in the swap rate; reduces Bermudan to a sequence of European-style problems solved iteratively — fast and accurate for single-factor models.
3. **PDE/tree on short-rate model**: Hull–White trinomial tree with Bermudan exercise — standard for callable bonds too. State is $r_t$ only, so backward induction is tractable. Multi-factor requires least-squares Monte Carlo or sparse grids.

Bermudan swaption values exceed European by a "Bermudan premium" typically 5–20% of premium for co-terminal structures, driven by the volatility of the swap rate and the number of exercise dates.

### 6.3.5 Worked example: European swaption

1y-into-5y payer, strike 4.00%, forward swap rate 4.10%, annuity $A(0)=4.40$, swaption vol 25% (lognormal, $\sqrt{T}=1$). $d_1 = (\ln(4.10/4.00) + 0.5\times0.0625)/0.25 = (0.0247+0.03125)/0.25=0.2238$; $d_2=0.2238-0.25=-0.0262$. $\Phi(d_1)=0.5886$, $\Phi(d_2)=0.4896$. $V = 4.40\times(0.041\times0.5886 - 0.040\times0.4896) = 4.40\times(0.02413-0.01958)=4.40\times0.00455=0.02002$ → 2.0% of notional per unit annuity... more precisely $V/A(0)=46$bp of notional... standard: payer swaption ≈ 2.0% of notional for ATM-forward. A receiver at same strike mirrors.

## 6.4 Exotic Interest-Rate Structures

### 6.4.1 Range accruals

Pay $\alpha_i \times N \times \mathbb{1}\{L_i \in [a,b]\}$ per period — a digital on the forward rate. Under Black, $\Pr(L_i\in[a,b]) = \Phi(d_a)-\Phi(d_b)$; price is sum of digitals. Range accruals are correlation-sensitive exotics used in structured notes; LMM Monte Carlo prices them exactly.

### 6.4.2 Digital caps/floors

Pay fixed amount if $L_i > K$: price $= N\alpha_i P(0,T_i)\Phi(d_2)$. Digitals have extreme gamma near the barrier — model risk is severe; desks hedge with tight strike ladders.

### 6.4.3 Ratchet and stepped-coupon notes

Coupons reset to a formula of past fixings (e.g., $c_i = \max(c_{i-1}, L_i + s)$). Path-dependent; priced by Monte Carlo on the short-rate or LMM. The ratchet feature creates negative convexity for the issuer and is a classic structured-product building block.

### 6.4.4 Callable/putable floaters and cancelable swaps

A floater callable by the issuer at par on coupon dates embeds a Bermudan put on the floater — effectively a Bermudan swaption into a receive-fixed swap (issuer calls = investor receives fixed). Cancelable swaps combine a swap with a swaption to unwind. These are priced by the same tree/LSM machinery as Bermudans.

### 6.4.5 Constant-maturity swap (CMS) products

Payoff depends on a swap rate $S(T,T_{mat})$ observed at future date $T$ — e.g., a CMS caplet pays $\max(S(T) - K,0)$. The swap rate is a weighted average of bond yields, not a traded asset; its volatility differs from forward-rate vols by a **convexity adjustment**. Under Gaussian models the adjustment is analytic (the swap rate is approximately Gaussian with computable variance); market practice uses convexity-adjusted Black on the swap rate. CMS exotics (CMS spread options, callable CMS) are correlation-heavy and model-sensitive.

### 6.4.6 Quanto and composite-rate products

Quanto caps pay in one currency a payoff computed on another currency's rate; the quanto adjustment involves the covariance between the foreign rate and the FX rate. Composite-rate notes fix to a formula mixing rates (e.g., USD LIBOR/SOFR minus EUR rate). Each requires joint modeling of rates and FX—typically a multi-factor Gaussian short-rate model correlated with FX dynamics (Chapter on international finance covers quanto adjustments; Brigo & Mercurio Ch. 14).

## 6.5 Calibration: The Volatility Surface Problem

The core calibration problem in rates is fitting a model to both the caplet vol curve and the swaption vol matrix simultaneously. Approaches:

1. **Caplet-first**: calibrate LMM $\sigma_i(t)$ to caplet vols exactly; then fit correlations $\rho_{ij}$ to swaption vols. Swaption vols are then approximately reproduced; residual errors of 1–5% relative are typical.
2. **Swaption-first**: prioritize the swaption matrix (more liquid for long-dated exotics); accept caplet misfit.
3. **Cheyette/Gaussian models**: parameterize forward volatilities $\sigma(t,T)$ directly; calibrate to both caps and swaptions via least squares on implied vols.
4. **SABR/LIBOR-market hybrid**: for smile in rates, stochastic-vol or SABR-type extensions of Black on each forward rate; LMM with local vol or stochastic vol (e.g., LMM-SV of Andersen & Brotherton-Ratcliffe).

**Model risk reality**: different models calibrated to the same vanillas can price Bermudans and exotics 5–15% apart. Production desks maintain model reserves and price exotics as weighted averages or with conservative bounds. For callable bonds (Chapter 07.07), the OAS spread absorbs much of the model ambiguity.

## 6.6 Negative Rates and the Post-2008 Regime

Negative policy rates (ECB deposit facility −0.5%, SNB, BoJ, Riksbank) broke the lognormal assumption: forward rates near zero make Black's formula degenerate (vol → 0, skew extreme). Adaptations:

- **Shifted Black / displaced diffusion**: model $L + \theta$ as lognormal with shift $\theta > 0$ (e.g., $\theta=1\%$); standard market practice for negative-rate swaptions.
- **Bachelier (normal) model**: arithmetic Brownian motion on rates; Black's formula replaced by normal CDF; handles negative rates naturally. Market quotes shifted toward Bachelier vols post-2015.
- **Gaussian HJM/short-rate models**: handle negative rates natively (rates are Gaussian); used for exotics where shifted-Black is inadequate.

The choice between lognormal-with-shift and normal models materially affects wing prices—model risk again, but now concentrated in the low-strike region.

## 6.7 Bermudan Numerical Methods in Detail

### 6.7.1 Longstaff–Schwartz algorithm

At each exercise date $t_k$ (backward from maturity):

1. Compute intrinsic value $I_k = \max(V_{swap}(t_k) - K, 0)\times A(t_k)$.
2. Regress discounted future cash flows on basis functions of state ($r_t$, swap rate, level/shape factors) using in-the-money paths only.
3. Exercise where $I_k > \hat{C}_k$ (estimated continuation).

Accuracy depends on basis functions (polynomials in swap rate + time typically suffice for 1-factor), number of paths, and the regression window. Standard errors ~0.5–2% of option value with 100k paths.

### 6.7.2 Andersen's boundary approximation

For Hull–White, assume exercise boundary $b(t)$ is linear: exercise payer swaption when swap rate $< b(t)$. Solve backward: at each date, compute the European-style value of remaining exercise opportunities given the boundary, update boundary by root-finding. Reduces Bermudan to $O(n_{dates})$ one-dimensional problems — fast enough for production xVA exposure on callable swaps.

### 6.7.3 PDE on factor models

For 1–2 factor Gaussian models, a 2D PDE in (time, state) with early-exercise constraint (penalty or operator-splitting) prices Bermudans deterministically. Multi-factor needs sparse-grid or Monte Carlo hybrid.

## 6.8 Summary

Interest-rate options decompose into caplets and swaptions priced by Black-type formulas on forward rates and annuity numéraires; the calibration challenge is reconciling caplet vols, swaption matrices, and smiles within a single model. Bermudan and callable structures require early-exercise numerics (LSM, boundary approximation, trees/PDEs). Post-2008 negative rates pushed the market toward shifted-Black, Bachelier, and Gaussian models. Chapter 07.07 applies the same machinery to callable bonds, MBS prepayment options, and inflation-linked exotics; Chapter 07.08 aggregates the resulting risk into portfolio immunization and ALM frameworks.
