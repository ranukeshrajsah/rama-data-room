---
title: "07. CDO Structures, Tranche Valuation, and Base Correlation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/07_cdo_tranches_and_base_correlation.md
document_type: document
last_reviewed: 2026-11-30
---
# 07. CDO Structures, Tranche Valuation, and Base Correlation

## 7.1 Introduction

Collateralized debt obligations (CDOs) tranche a portfolio's credit losses into layers — equity absorbs the first losses, mezzanine the middle, senior the tail. This chapter develops CDO mechanics, tranche valuation under the large homogeneous pool model, the base-correlation framework that market participants use to quote tranche prices, the implied-correlation skew that revealed the Gaussian copula's inadequacy, and the structured products (synthetic CDOs, index tranches, nth-to-default) built on these foundations.

**Canonical references.** Hull, Ch. 34 (CDOs); Brigo, Pallavicini & Torresetti, *Credit Models and Their Calibration*; O'Kane, *Modelling Single-name and Multi-name Credit Derivatives*; Schönbucher, Ch. 11; Li (2000); Gorton & Metrick on CDO market structure.

## 7.2 CDO Mechanics

### 7.2.1 Structure

A cash CDO securitizes a portfolio of bonds/loans; a synthetic CDO uses CDS to transfer credit risk without selling the assets. Either way, the structure:

1. **Reference portfolio**: $n$ obligors (loans, bonds, CDS) with notionals, PDs, LGDs, correlations.
2. **Tranches**: loss layers defined by attachment/detachment points $[A,D]$ as fractions of portfolio notional. Equity tranche $[0,3\%]$, mezzanine $[3\%,7\%]$, senior $[7\%,100\%]$ are standard index-tranche boundaries.
3. **Waterfall**: cash flows (coupons, principal, recoveries) flow sequentially — senior gets paid first, equity last; losses hit equity first, then mezzanine, then senior.

### 7.2.2 Tranche loss and payoff

For portfolio loss rate $L$ (fraction of notional lost), tranche $[A,D]$ suffers loss

$$L_{tranche} = \min\bigl(\max(L - A, 0),\ D - A\bigr).$$

The tranche's outstanding notional is $D-A$ minus cumulative losses; its coupon is paid on the outstanding notional. Equity tranche ($A=0$) takes the first losses — it's the "first-loss piece" providing credit enhancement to senior tranches.

### 7.2.3 Tranche pricing under LHP

Under the large homogeneous pool model (Chapter 08.06.3), portfolio loss $L$ is a function of the systematic factor $X$: $L = \lambda\, p(X)$ where $p(X) = \Phi\bigl(\frac{\Phi^{-1}(p)-\sqrt\rho X}{\sqrt{1-\rho}}\bigr)$. The tranche expected loss is

$$EL_{[A,D]} = \mathbb{E}\bigl[L_{tranche}(X)\bigr] = \int L_{tranche}(X)\,\phi(X)\,dX,$$

computed by integrating over the factor distribution — a one-dimensional integral, fast and exact within the model. The tranche spread $s_{[A,D]}$ solves the CDS-like valuation: premium leg on outstanding notional vs. protection leg of tranche losses. This is the **Markovian/LHP tranche pricer** — the industry workhorse for index tranches and CDO pricing before base correlation.

### 7.2.4 Worked example: equity tranche EL

Portfolio: $p=1\%$, $\lambda=50\%$, $\rho=0.2$, tranche $[0,3\%]$. The tranche is wiped out when portfolio loss exceeds 3%, i.e., when $p(X) > 0.06$, i.e., $X < x^*$ where $p(x^*)=0.06$: $\Phi^{-1}(0.06) = -1.555 = (\Phi^{-1}(0.01) - \sqrt{0.2}x^*)/\sqrt{0.8}$ → $-1.555\times0.894 = -2.326 - 0.447x^*$ → $-1.390+2.326 = -0.447x^*$ → $x^* = -2.095$. So equity tranche is wiped when systematic factor $X < -2.095$ ($\Pr = 1.8\%$). Expected tranche loss $= \mathbb{E}[\min(L, 0.03)]$ — requires integrating the loss function; roughly, equity tranche EL is a large fraction of its 3% notional (equity tranches typically have EL ~30–60% of notional for IG portfolios — they're risky!).

## 7.3 Base Correlation

### 7.3.1 Definition

Base correlation is the market's quoting convention for tranche prices. For tranche $[A,D]$, define the **base tranche** $[0,D]$ (equity-to-detachment). Its expected loss under correlation $\rho$ is $EL(0,D;\rho)$. The **base correlation** $\rho(D)$ is the correlation parameter that reproduces the market price of the base tranche $[0,D]$:

$$P_{mkt}[0,D] = P_{model}[0,D;\ \rho(D)].$$

Once base correlations are known for all detachment points $D$, any tranche $[A,D]$ is priced by **tranche subtraction**:

$$P[A,D] = \frac{(D-A)\,P[0,D] - (D-A)\,P[0,A]\text{-adjusted}}{}$$

more precisely, tranche $[A,D]$ value = value of $[0,D]$ minus value of $[0,A]$ (the "on-the-run" or "tranche subtraction" formula), since $L_{[A,D]} = L_{[0,D]} - L_{[0,A]}$.

### 7.3.2 The implied correlation skew

Base correlations vary with detachment point $D$ — this is the **correlation skew**. Empirically (CDX/iTraxx tranches):

- Equity tranches ($D=3\%$): high implied correlation (~30–50%) — equity protection is cheap when correlation is high (diversification makes catastrophic losses less likely... actually high correlation makes equity losses *more* likely in bad states but the equity tranche is already likely to be hit; the relationship is subtle).
- Mezzanine ($D=7–10\%$): lowest implied correlation (~10–20%) — the "belly" of the skew.
- Senior ($D=15–30\%$): rising again (~20–30%).

The skew is **arbitrage-violating** within the Gaussian copula: a single correlation cannot fit all tranches simultaneously. This is the famous **base correlation arbitrage** — the model is internally inconsistent, yet the market quotes it because it's the only practical quoting convention. The skew's existence is direct evidence that the Gaussian copula's dependence structure is wrong (no single $\rho$ reproduces all tranche prices).

### 7.3.3 Arbitrage constraints

No-arbitrage requires base correlation $\rho(D)$ to be non-decreasing in $D$ (higher detachment = more senior = less sensitive to correlation... actually the constraint is on tranche values: $P[0,D]$ must be convex in $D$). The market skew sometimes violates these — **calendar arbitrage** (same tranche different maturities) and **base correlation arbitrage** (tranche subtraction producing negative values) are monitored. Models that fit the skew (e.g., local correlation, stochastic correlation, copula with tail dependence) resolve the arbitrage but lose the quoting simplicity.

## 7.4 Synthetic CDOs and Structured Products

### 7.4.1 Synthetic CDO mechanics

A synthetic CDO doesn't securitize bonds — it uses CDS on reference names. The structure: an SPV sells protection on a portfolio via CDS to create tranches, funded by issuing tranche notes to investors. Investors in senior tranches receive coupon + principal protected by subordination; equity investors get high coupon but first-loss exposure. Synthetic CDOs dominated pre-2008 because they avoided asset transfer and could be created on any reference portfolio — including portfolios of CDS on other CDO tranches (**CDO-squared**, correlation of correlations — the ultimate model-risk product).

### 7.4.2 nth-to-default baskets

A simpler multi-name product: payoff triggered by the $k$-th default in a basket of $n$ names. Pricing requires the joint default distribution — under Gaussian copula/LHP, nth-to-default spreads are computed from the distribution of default counts. These products are sensitive to correlation but less complex than tranches (no waterfall, single trigger).

### 7.4.3 Index tranches

CDX/iTraxx tranches are standardized: on-the-run series with fixed attachment points (0–3%, 3–7%, 7–10%, 10–15%, 15–30% for CDX IG). They trade on correlation views — investors long correlation buy equity protection (or sell it); the tranche market is the purest expression of correlation trading. Implied correlation is the market's correlation quote, analogous to implied volatility for options.

## 7.5 Model Comparison and Production Practice

| Model | Correlation input | Fit to tranches | Arbitrage-free | Use |
|---|---|---|---|---|
| LHP/Gaussian copula | Single $\rho$ | Cannot fit skew | No (skew) | Quoting, Basel |
| Base correlation | $\rho(D)$ per tranche | Fits by construction | Partial | Market standard |
| t-copula | $\rho, \nu$ | Better tail fit | Yes (mostly) | Exotics, stress |
| Dynamic correlation | Time-varying $\rho_t$ | Fits dynamics | Yes | Wrong-way, CVA |
| Intensity models | Factor loadings | Flexible | Yes | Portfolio, XVA |

Production desks use base correlation for quoting/index tranches (market convention), but price exotics and CVA with richer models (t-copula, dynamic correlation, or full Monte Carlo on reduced-form intensities). The model risk is enormous: different models calibrated to the same tranche prices can value bespoke tranches 10–30% apart.

## 7.6 The 2008 CDO Crisis: A Cautionary Tale

Pre-2008, CDOs on mortgage-backed securities (RMBS CDOs, CDO-squared) were priced with Gaussian copula models using correlations calibrated to IG corporate tranches (~20–30%) — completely inappropriate for housing credit, where correlations were far higher and asset values (house prices) were correlated nationally. When housing fell, equity tranches were wiped out, mezzanine followed, and even "AAA" senior tranches (rated on model outputs) took losses. The models weren't arbitraged — they were miscalibrated to the wrong asset class and wrong correlation regime. The crisis demonstrated that correlation models are only as good as their calibration assumptions, and that model risk in structured credit is existential.

## 7.7 Worked Examples

**Example 1 (tranche spread).** CDX IG 5Y, portfolio spread ~60bp. Equity tranche [0,3%] might trade at ~2000–4000bp running (equity investors demand huge coupon for first-loss risk); mezzanine [3,7%] at ~200–400bp; senior [7,100%] at ~20–40bp. The weighted average ≈ index spread — tranche spreads are the market's decomposition of index risk by loss layer.

**Example 2 (base correlation extraction).** Given market price of [0,7%] base tranche, find $\rho(7\%)$ s.t. model price matches; then [0,10%] gives $\rho(10\%)$; [0,3%] gives $\rho(3\%)$. The tranche [3,7%] is priced by subtraction. If $\rho(3\%)=0.35$, $\rho(7\%)=0.15$, $\rho(10\%)=0.25$ — the skew is visible.

**Example 3 (nth-to-default).** 10-name basket, 5Y, each PD 2%, correlation 0.2. Probability of ≥1 default ≈ $1-(1-0.02)^{10}\times$ correlation adjustment ≈ 18–22% (higher than independence's 18.3% due to correlation). First-to-default spread ~ sum of single-name spreads minus correlation benefit.

## 7.8 Summary

CDOs tranche portfolio credit risk into loss layers priced by expected tranche loss under the LHP model; base correlation is the market's per-tranche quoting convention that fits prices by construction but embeds an arbitrage-violating skew — direct evidence of the Gaussian copula's inadequacy. Synthetic CDOs, index tranches, and nth-to-default baskets are the traded expressions of correlation views. The 2008 crisis showed that correlation calibration, not just model mechanics, determines whether structured credit pricing is sound. Chapter 08.08 develops regulatory capital for these exposures; Chapter 08.09 covers Monte Carlo portfolio simulation for credit VaR.
