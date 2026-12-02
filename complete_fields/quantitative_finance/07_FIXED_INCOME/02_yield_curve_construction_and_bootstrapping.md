---
title: "02. Yield Curves: Construction, Bootstrapping, and Interpolation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/02_yield_curve_construction_and_bootstrapping.md
document_type: document
last_reviewed: 2026-11-30
---
# 02. Yield Curves: Construction, Bootstrapping, and Interpolation

## 2.1 Introduction

The yield curve is the central data structure of fixed-income finance: a function $D(0,T)$ (or equivalently $r(0,T)$ or $f(0,T)$) mapping maturity to discount factor, zero rate, or instantaneous forward rate. Every bond price, swap rate, option value, and risk sensitivity is computed against a curve. This chapter develops the machinery of curve construction: instrument selection, the bootstrapping recursion, interpolation choices and their consequences, multi-curve and OIS-discounting frameworks, benchmark transition (LIBOR → SOFR/€STR), and the smoothing models (Nelson–Siegel–Svensson) used when raw market quotes must be regularized.

**Canonical references.** Tuckman & Serrat, *Fixed Income Securities*, Ch. 5–8; Brigo & Mercurio, Ch. 3; Hull, Ch. 4–5; Andersen & Piterbarg, *Interest Rate Modeling*, Vol. I, Ch. 2–3.

## 2.2 Curve Types and Their Relationships

Four curves describe the same market information in different coordinates:

1. **Discount (zero) curve** $D(0,T) = P(0,T)$: price of $1 paid at $T$. All valuation flows through this object.
2. **Zero-coupon (spot) curve** $r(0,T) = -\ln D(0,T)/T$: the yield of a ZCB, expressed as a continuously compounded rate.
3. **Par yield curve** $c(T)$: coupon rate at which a bond/swap of maturity $T$ prices at par. Swap markets quote par swap rates.
4. **Instantaneous forward curve** $f(0,T) = -\partial_T \ln D(0,T) = \partial_T [r(0,T)T]$: the marginal rate at which discounting occurs at time $T$.

Relations: $D(0,T) = \exp\bigl(-\int_0^T f(0,s)\,ds\bigr)$; $r(0,T) = \frac{1}{T}\int_0^T f(0,s)\,ds$; and the forward rate for $[S,T]$ is

$$F(0;S,T) = \frac{1}{T-S}\int_S^T f(0,s)\,ds = -\frac{\ln D(0,T) - \ln D(0,S)}{T-S},$$

the rate implied by buying the $S$-discount bond and selling the $T$-discount bond (a forward ZCB). Par swap rates relate to discount factors by

$$S_N = \frac{D(0,T_0) - D(0,T_N)}{\sum_{i=1}^N \alpha_i D(0,T_i)},$$

for a swap with fixed-leg payment times $T_i$, accruals $\alpha_i$, and notional exchange implicit (standard for swaps valued at par with unit notional).








## 2.3 Market Instruments and Their Hierarchy

A typical USD curve stack, in order of maturity and reliability:

| Segment | Instruments | Role |
|---|---|---|
| $O/N$–3M | Fed funds effective / SOFR O/N | Money-market rates |
| 3M–2Y | SOFR futures, FRAs, OIS | Short end |
| 2Y–10Y | SOFR swaps, futures | Belly |
| 10Y–30Y | Swaps, long bonds | Long end |

In EUR: €STR OIS swaps dominate; in GBP: SONIA OIS swaps; in JPY: TONA OIS. Government bond curves (UST, Bund, gilt) are built separately and differ from OIS curves by the swap spread. Each curve type answers a different question: OIS curves discount collateralized derivatives; government curves price bonds; LIBOR/single-name curves (pre-2023) projected floating payments.

Instrument choice matters because different instruments embed different credit and liquidity premia. Post-2008, the OIS curve became the discounting standard for collateralized derivatives precisely because OIS rates are nearly risk-free (they reference overnight rates with daily margining), whereas LIBOR contained bank credit and term liquidity premia. After the 2023 LIBOR cessation, the projection side moved to SOFR/€STR compounded-in-arrears or term rates (CME Term SOFR, ICE Term SONIA).

## 2.4 Bootstrapping: The Zero Curve from Deposits and Swaps

### 2.4.1 Setup

Let pillar maturities $T_1 < T_2 < \cdots < T_n$ with market instruments $I_1,\dots,I_n$. Unknowns: discount factors $D_1,\dots,D_n$ at the pillars (intermediate cash-flow dates handled by interpolation). The bootstrap solves sequentially: instrument $I_k$ involves only discount factors $D_1,\dots,D_k$, so $D_k$ is recovered once earlier factors are known.

### 2.4.2 Deposits and FRAs (short end)

A deposit or FRA fixing at $S$ for $[S,T]$ at simple rate $L$ implies

$$D(0,T) = D(0,S)\,\frac{1}{1 + L\,\alpha(S,T)}.$$

For an O/N deposit with $\alpha = 1/360$ (USD convention), $D(0,T) = (1+L/360)^{-1}$ for the overnight period. Compounding daily deposits over a week gives the O/N–1W segment.

### 2.4.3 Swaps

A par swap with fixed rate $S_N$ maturing $T_N$ and fixed payments at $T_1<\cdots<T_N$ satisfies

$$S_N \sum_{i=1}^N \alpha_i D(0,T_i) = D(0,T_0) - D(0,T_N).$$

If $T_N$ is the new pillar and all $D(0,T_i)$, $i<N$, are known or interpolable, solve for $D_N = D(0,T_N)$:

$$D_N = \frac{D(0,T_0) - S_N\sum_{i=1}^{N-1}\alpha_i D_i}{1 + S_N\alpha_N}.$$

This recursion assumes the fixed-leg payment dates coincide with pillars; in practice intermediate dates are interpolated on the curve being built. Two standard algorithms exist: (a) **iterative bootstrap**—solve $D_k$ treating interpolation as a function of unknowns and iterate until repricing all instruments to tolerance; (b) **global solve**—parameterize the curve (e.g., NSS) and minimize instrument price errors by least squares or Newton iteration.

### 2.4.4 Bond bootstrap

For a coupon bond maturing at pillar $T_k$ with price $P_k$ (clean + accrued),

$$P_k^{dirty} = \sum_{j} c_j D(0,t_j) + 100\,D(0,T_k),$$

where earlier cash-flow dates $t_j$ use interpolated discount factors. Solve for $D(0,T_k)$ given $P_k$. Government curves in the US are bootstrapped from on-the-run and off-the-run Treasuries with liquidity adjustments; EUR uses Bunds, OATs, BTps with issuer-spread treatment (sovereign curve vs. OIS differ by cross-bond basis).

### 2.4.5 Worked bootstrap example

Market: 1Y deposit 4.00% (Act/360), 2Y swap 4.10% semi-annual, 3Y swap 4.20% semi-annual, all annual-equivalent continuous output.

- 1Y deposit: $\alpha=1.0$ (Act/360 ≈ 365/360 ≈ 1.0139 for a full year — use actual day count; for illustration take $\alpha=1$): $D_1 = 1/(1+0.04) = 0.96154$ → $r(1) = 3.922\%$.
- 2Y swap pays 1.025 each 6M ($\alpha=0.5$): $S = 0.041$. Need $D_{0.5}$ first: interpolate between $D(0)=1$ and $D_1$: flat-forward gives $D(0.5) = \sqrt{0.96154} = 0.98058$. Then $0.041(0.5\cdot0.98058 + 0.5\cdot D_2 + 0.5\cdot D_{1.5}) = 1 - D_2$. Need $D_{1.5}$ too — interpolate between $D_1, D_2$; this is where iterative bootstrapping matters. Standard shortcut: assume intermediate payments use interpolated factors and iterate.

A cleaner textbook example: annual-pay swaps at 1Y,2Y,3Y with rates 4%,4.1%,4.2% and only annual cash flows:

- $D_1 = 1/1.04 = 0.96154$
- $0.041(D_1 + D_2) = 1 - D_2 \Rightarrow D_2 = (1 - 0.041\times0.96154)/1.041 = 0.92284$
- $0.042(D_1 + D_2 + D_3) = 1 - D_3 \Rightarrow D_3 = (1 - 0.042(0.96154+0.92284))/1.042 = 0.88403$

Spot rates: $r(1)=3.92\%, r(2)=4.02\%, r(3)=4.13\%$ continuous. Note $r(T) > S_N$ typically when curve rises—the par rate is an average of spot rates.

## 2.5 Interpolation Methods

The choice of interpolation determines both repricing accuracy and the shape of implied forwards. Options:

1. **Linear on zero rates** $r(0,T)$: simple, produces piecewise-constant forward rates with jumps at pillars; forwards can be non-monotone.
2. **Linear on discount factors** $\log D$ vs. $T$ (i.e., linear in $rT$): equivalent to piecewise-constant instantaneous forward $f$ between pillars. This is the most common production choice for OIS curves—**flat-forward interpolation**.
3. **Linear on log discount factors**: $\ln D$ linear in $T$ — same as (2).
4. **Cubic spline on zero rates or log-DFs**: smoother forwards but can produce negative or oscillating forwards; requires care with boundary conditions.
5. **Monotone convex / Hagan–West interpolation**: designed to preserve positive, non-oscillatory forward curves; now standard in major vendor systems (e.g., used in many OIS curve constructions).
6. **Parametric curves** (Nelson–Siegel–Svensson, Section 2.8): globally smooth, few parameters, but may not fit all market quotes exactly; used for central-bank style curves and extrapolation.

**Key principle:** interpolate on a quantity whose implied forwards are economically sensible. Interpolating zero rates linearly can generate forward-rate spikes; interpolating log discount factors with flat forwards is the industry default for good reason. For dates before the first pillar, flat extrapolation of the short rate or interpolation to $D(0)=1$ is used; beyond the last pillar, flat forward (constant instantaneous rate) or parametric extrapolation is standard—extrapolation choice materially affects long-dated exposure and XVA.

**Worked example.** $D_1=0.96154$ at 1Y, $D_2=0.92284$ at 2Y. Flat-forward interpolation at $t=1.5$: $D(1.5) = D_1 \cdot (D_2/D_1)^{(1.5-1)/(2-1)} = 0.96154\times(0.95976)^{0.5} = 0.94174$. The implied 6M forward rate between 1Y and 2Y is $f = -\ln(D_2/D_1)/(1) = 4.12\%$; the 3M forward from 1.5 to 1.75 uses the same $f$—piecewise-constant forwards create kinks in swaption vol surfaces calibrated off the curve.

## 2.6 The Multi-Curve Framework

Pre-2008, a single LIBOR curve served both discounting and projection. The 2008 credit crisis exposed the flaw: LIBOR embeds bank credit/term-premium, so discounting collateralized cash flows at LIBOR overstates discount rates. The modern framework uses:

- **Discounting curve**: OIS (overnight indexed swap) rates, reflecting the actual funding/collateral rate for a CSA-covered position.
- **Projection curves**: one per index tenor (3M term SOFR/SONIA, 6M, 12M) for forecasting floating payments.

A vanilla interest-rate swap's value under multi-curve discounting is

$$V = N\sum_{i=1}^{N_f} \alpha_i^{flt} L_i^{proj} D^{OIS}(0,T_i) - N\, S\sum_{j=1}^{N_{fix}} \alpha_j^{fix} D^{OIS}(0,T_j),$$

where $L_i^{proj}$ is the forward rate projected from the tenor curve, e.g., for a 3M index,

$$L_i^{proj} = \frac{1}{\alpha_i}\left(\frac{D^{3M}(0,T_{i-1})}{D^{3M}(0,T_i)} - 1\right),$$

computed on the **3M projection curve**, while every discount factor is OIS. The difference between projection and discounting curves creates the **tenor basis**: 3M SOFR forwards exceed OIS-implied rates by a spread reflecting bank funding and term liquidity premia (post-LIBOR, the basis persists between compounded-in-arrears SOFR and term SOFR, and across tenors).

**Basis swaps** quote the spread $b$ added to one index to equate it to another:

$$\sum_i \alpha_i (L^{3M}_i + b) D_i = \sum_j \alpha_j L^{6M}_j D_j.$$

The basis curve itself must be bootstrapped consistently with the OIS discount curve—typically basis instruments are added as a layer on top of the OIS curve (e.g., additive spread on the 3M projection curve calibrated to 3s6s basis swaps and FRAs).

## 2.7 OIS Discounting and Collateral Mechanics

Under a CSA (credit support annex), variation margin is exchanged daily, so the effective discount rate for collateralized flows is the rate earned on posted collateral—typically the OIS rate on the collateral currency. The valuation identity becomes

$$V^{csa}(0) = \mathbb{E}^{Q^{OIS}}\left[\sum_i CF_i \prod_{j\le i} \frac{1}{1+\alpha_j r^{OIS}_j}\right],$$

justifying OIS discounting. For uncollateralized or partially collateralized trades, funding and credit adjustments (FVA, CVA, Chapter 09.04) modify the discounting; the pure OIS framework is the risk-free benchmark.

The OIS curve itself is bootstrapped from OIS swap rates: a spot OIS exchanging fixed $S$ for compounded overnight over $[0,T]$ satisfies

$$S \sum_i \alpha_i D(0,T_i) = 1 - D(0,T),$$

identical in form to the single-curve swap formula but with overnight-compounded floating leg. The telescoping still holds because daily compounding of the floating leg reproduces the discount-factor ratio. OIS swap rates are the cleanest risk-free rates available; their term structure embeds only monetary-policy expectations and term premium—no credit premium—making them the preferred input for term-structure modeling (Chapter 07.04–07.05).

## 2.8 Nelson–Siegel and Nelson–Siegel–Svensson

When market quotes are noisy or one needs a smooth, arbitrage-free curve for extrapolation and scenario generation, parametric forms are used. The Nelson–Siegel zero-rate curve is

$$r(0,T) = \beta_0 + \beta_1 \frac{1 - e^{-T/\tau_1}}{T/\tau_1} + \beta_2\left(\frac{1 - e^{-T/\tau_1}}{T/\tau_1} - e^{-T/\tau_1}\right).$$

Interpretation: $\beta_0$ = long-run level, $\beta_1$ = short-end slope component, $\beta_2$ = curvature hump at maturity $\approx \tau_1$. The Svensson extension adds a second hump:

$$r(0,T) = \beta_0 + \beta_1 \mathcal{L}(T/\tau_1) + \beta_2\bigl[\mathcal{L}(T/\tau_1) - e^{-T/\tau_1}\bigr] + \beta_3\bigl[\mathcal{L}(T/\tau_2) - e^{-T/\tau_2}\bigr],$$

with $\mathcal{L}(x) = (1-e^{-x})/x$. NSS has 6 parameters ($\beta_0,\beta_1,\beta_2,\beta_3,\tau_1,\tau_2$) and fits most government curves well; it is the standard for central-bank yield-curve publication and for generating realistic curve scenarios in ALM and XVA stress testing.

**Fitting:** minimize $\sum_k w_k \bigl(P_k^{model} - P_k^{mkt}\bigr)^2$ over parameters, or fit to zero rates directly. Nonlinear least squares (Levenberg–Marquardt) is standard; weights reflect bid/ask and liquidity. NSS curves guarantee smooth forwards and positive discount factors if parameters are constrained ($\beta_0>0$ typically; forwards can still go slightly negative, which is acceptable post-2008).

**Calibration quality check:** reprice all input instruments; typical errors should be <0.5 bp on liquid OIS swaps. NSS cannot fit kinks (e.g., around policy-meeting dates or bond-auction cycles) — for those, splines or local interpolation are preferred.

## 2.9 Cross-Currency Curves and Basis

For multi-currency derivatives, each currency needs its own OIS curve, and cross-currency basis swaps quote the spread between currencies' funding. The FX-implied basis arises because dollar funding is scarcer; a EUR investor hedging USD exposure pays/receives the cross-currency basis. Curve construction for quanto and cross-currency exotics requires the FX-forward curve $F(0,T) = S_0 D_{for}(0,T)/D_{dom}(0,T)$ and consistent treatment of collateral in each currency (CSA currency choice affects discounting).

## 2.10 Benchmark Transition: LIBOR to SOFR/€STR

The cessation of USD LIBOR (June 2023 panel end; synthetic publication through 2024 for legacy contracts) and EUR LIBOR/ EONIA transitions restructured curve construction:

- **SOFR** is a broad Treasury repo rate—nearly risk-free, backward-looking, published daily. SOFR OIS swaps form the discount curve. Term SOFR (CME) is a forward-looking term rate derived from SOFR futures, used for business-loan-style products and some derivatives fallback.
- **€STR** replaced EONIA as the euro overnight rate; €STR OIS is the discount curve; term €STR (EMMI) provides forward-looking rates.
- **Fallbacks:** ISDA/ARRC protocols specified credit-spread-adjusted fallback (SOFR + fixed spread, e.g., 3M USD LIBOR → 3M Term SOFR or compounded SOFR + 26.161 bp spread for cash products; derivatives use compounded-in-arrears SOFR with observation-shift).
- **Basis consequences:** Term SOFR vs. compounded SOFR introduces a term-vs-overnight basis that must be modeled; curves now carry both an OIS curve and term-rate basis curves.

For curve builders, the practical change is that the "projection" curve for USD swaps is built from Term SOFR or SOFR futures-compounded rates, while discounting stays on SOFR OIS. The multi-curve machinery of Section 2.6 applies unchanged—only the index names and the persistence of basis changed.

## 2.11 Curve Risk and Sensitivities

Curve-level risk is managed via:

- **Bucketed DV01**: sensitivity to parallel shifts of each curve vertex (1Y, 2Y, 5Y, 10Y, 30Y), computed by bumping the market quote and re-bootstrapping.
- **Key-rate durations** on the zero curve (Chapter 07.03).
- **Scenario shocks**: parallel, steepener/flattener, butterfly applied to zero rates or forwards, then re-bootstrap.

In XVA, the exposure simulation (Chapter 09.02) evolves the entire curve—typically via a short-rate model or a factor model (PCA: level, slope, curvature)—and re-discounts at each future date, so curve construction quality directly determines CVA accuracy.

## 2.12 Worked Example: Bootstrapping a 5-Point OIS Curve

Given OIS swap rates (annual fixed, annual payments, semi-annual compounding equivalent—use continuous for clarity): 1Y 4.00%, 2Y 4.10%, 3Y 4.20%, 5Y 4.30%, 10Y 4.35%.

Sequential bootstrap (annual cash flows, $S_N \sum_{i=1}^N D_i = 1 - D_N$):

- $D_1 = 1/1.04 = 0.961538$
- $D_2 = (1 - 0.041\times0.961538)/1.041 = 0.922761$... compute precisely: $0.041\times0.961538=0.039423$; $1-0.039423=0.960577$; $/1.041 = 0.922748$. $r(2) = -\ln(0.922748)/2 = 4.017\%$.
- $D_3$: $0.042\times(0.961538+0.922748)=0.079137$; $D_3 = (1-0.079137)/1.042 = 0.883772$. $r(3)=4.113\%$.
- $D_5$ requires $D_4$ at 4Y (interpolate or add a 4Y quote; suppose 4Y swap 4.28%): $D_4 = (1-0.0428(0.961538+0.922748+0.883772))/1.0428$. Sum=2.768058; $\times0.0428=0.118472$; $D_4=(1-0.118472)/1.0428=0.845427$. Then 5Y: $0.043\times(2.768058+0.845427)=0.155328$; $D_5=(1-0.155328)/1.043=0.809757$. $r(5)=4.222\%$.
- 10Y similarly yields $D_{10}\approx 0.648$ → $r(10)\approx4.34\%$.

Par swap rates rise slower than spot rates because each new rate averages prior discount factors; spot curve is steeper than par curve.

## 2.13 Summary

Yield-curve construction is an inverse problem: market prices → discount factors via sequential bootstrap, with interpolation supplying values at non-pillar dates. The modern stack separates OIS discounting from tenor-specific projection curves, embeds cross-currency and tenor bases, and—after LIBOR—relies on overnight-compounded risk-free rates plus term-rate overlays. Parametric curves (NSS) handle smoothing and extrapolation; splines handle exact repricing. Every downstream model in Chapters 07.04–07.08 consumes this curve as its initial condition.
