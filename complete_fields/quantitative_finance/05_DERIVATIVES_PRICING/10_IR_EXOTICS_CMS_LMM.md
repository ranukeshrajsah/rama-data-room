---
title: "Interest-Rate Derivatives II: Exotics, CMS, and the LIBOR Market Model"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/10_IR_EXOTICS_CMS_LMM.md
document_type: document
last_reviewed: 2026-11-30
---
# Interest-Rate Derivatives II: Exotics, CMS, and the LIBOR Market Model

## 10.1 Exotic Interest-Rate Derivatives

The vanilla rate derivatives — swaps, caps, floors, swaptions — are the liquid core of the rates market. Around them sits a vast ecosystem of exotic structures that embed optionality, path dependence, or multi-rate exposure. This chapter covers the major exotic families: constant-maturity swaps (CMS), range accruals, callable and puttable bonds, steepeners and flatteners, basis swaps, cross-currency swaps, quanto and composite rate derivatives, and the LIBOR market model (LMM) that prices most of them.

The pricing challenge for rate exotics is that they depend on the **entire term structure**, not just one rate. A CMS option depends on a swap rate that itself depends on the yield curve; a range accrual depends on the path of a rate over many fixing dates; a callable bond depends on the short rate and the entire forward curve. This pushes pricing toward multi-factor models (LMM, multi-factor Hull–White) and Monte Carlo simulation.

![European call & put payoff at expiry](assets/option_payoff.png) <!-- asset:quantitative_finance-option_payoff.png -->

## 10.2 Constant-Maturity Swaps (CMS)

### 10.2.1 Definition

A constant-maturity swap (CMS) is a swap where the floating leg pays a **swap rate** (e.g., the 10-year swap rate) rather than a LIBOR rate. The CMS leg pays $N \cdot S(T_{i-1}; T_n) \cdot \Delta t_i$ at each payment date, where $S(T_{i-1}; T_n)$ is the $n$-year swap rate observed at $T_{i-1}$. The fixed leg pays $N \cdot K \cdot \Delta t_i$.

CMS swaps are used for yield enhancement (the CMS rate is typically higher than LIBOR for upward-sloping curves) and for hedging long-dated liabilities.

### 10.2.2 CMS options

A **CMS caplet** is an option on the CMS rate: it pays $N \cdot \Delta t_i \cdot \max(S(T_{i-1}; T_n) - K, 0)$ at $T_i$. The challenge is that the CMS rate $S(T_{i-1}; T_n)$ is itself a nonlinear function of the discount factors $P(T_{i-1}, T_j)$ — it is a ratio of a bond price to an annuity. This makes the CMS rate's distribution non-lognormal even under lognormal forward rates, and the standard Black formula does not apply directly.

![GBM stock price path (μ=8%, σ=20%, daily steps)](assets/gbm.png) <!-- asset:quantitative_finance-gbm.png -->

### 10.2.3 The CMS convexity adjustment

The key issue is **convexity**: the CMS rate is a convex function of the bond prices, so its expected value under the risk-neutral measure exceeds its forward value. The **convexity adjustment** corrects for this:

$$\mathbb{E}^{T_i}[S(T_{i-1}; T_n)] \approx S_{fwd} + \text{convexity adjustment},$$

where $S_{fwd}$ is the forward CMS rate and the adjustment depends on the volatility of the swap rate and the covariance between the swap rate and the numeraire (the annuity). The adjustment is approximately

$$\text{adj} \approx S_{fwd} \cdot \sigma_S^2 \cdot T_{i-1} \cdot \left(\frac{\text{duration of swap}}{\text{annuity duration}}\right),$$

but the exact formula requires a model for the joint dynamics of rates and annuities — typically the LMM or a multi-factor Gaussian model.

### 10.2.4 Pricing CMS options

CMS options are priced by:

- **LMM with Monte Carlo:** simulate the forward rates, compute the CMS rate at each fixing, apply the payoff. The convexity adjustment emerges naturally from the simulation.
- **SABR model for swap rates:** the SABR model (§18) is calibrated to the swaption vol surface and used to price CMS options via the SABR formula with a convexity adjustment.
- **Convexity-adjusted Black:** use the Black formula with the convexity-adjusted forward and an adjusted volatility.

**Worked example — CMS caplet.** A 10-year CMS caplet on the 10-year swap rate with strike 5%, notional 100M, quarterly payments. Under LMM, simulate the forward rates, compute the 10y swap rate at each fixing, apply $\max(S - 5\%, 0)$. The convexity adjustment for a 10y swap rate is typically ~10–30bp depending on vol — significant for pricing.


















## 10.3 Range Accruals

### 10.3.1 Definition

A range accrual pays a coupon proportional to the **number of days** (or fixings) that a reference rate stays within a specified range $[L, U]$. For example, a range accrual on 3-month LIBOR pays $c \cdot \frac{n_{in}}{n_{total}}$ where $n_{in}$ is the number of fixings where $L \le L_i \le U$ and $n_{total}$ is the total number of fixings.

### 10.3.2 Pricing

The range accrual is a basket of **digital options** — each fixing's contribution is a digital on whether the rate is in range. For $n$ fixings, the payoff is

$$\text{Payoff} = c \sum_{i=1}^n \mathbf{1}_{L \le L(T_{i-1}; T_{i-1}, T_i) \le U} \cdot \Delta t_i.$$

Each indicator is a digital on the forward rate, priced by the digital formula. The range accrual is the sum of $n$ digital prices — no path dependence beyond the individual fixings (assuming the rate is observed at discrete dates).

**Worked example — range accrual.** 3-month LIBOR range accrual, $L = 3\%$, $U = 6\%$, $c = 10\%$ p.a., 1 year, quarterly fixings ($n = 4$). Each quarter, the probability that 3m LIBOR is in [3%, 6%] is ~60–70% under typical forwards. The expected coupon is ~$10\% \times 0.65 \times 4/4 \approx 6.5\%$ — the range accrual offers enhanced yield if rates stay in range, but pays zero if rates exit the range.

### 10.3.3 Variations

- **Digital range accrual:** pays a fixed amount if the rate is in range at each fixing (not proportional to days).
- **Range accrual with knockout:** the note knocks out if the rate exits the range — combines range accrual with barrier.
- **Range accrual on swap rates:** the reference is a swap rate, not LIBOR — requires swaption digitals.

## 10.4 Callable and Puttable Bonds

### 10.4.1 Callable bonds

A callable bond gives the issuer the right to redeem the bond at a call price $K_{call}$ on specified dates. The bond is equivalent to a straight bond minus a Bermudan call option on the bond's price. Pricing requires a short-rate model (Hull–White, CIR) and a trinomial tree with exercise at call dates.

The callable bond's yield is higher than a straight bond (the investor is short the call option), compensating for the call risk. The call feature is typically exercised when rates fall (bond prices rise) — the issuer refinances at lower rates.

### 10.4.2 Puttable bonds

A puttable bond gives the holder the right to sell the bond back to the issuer at a put price $K_{put}$ on specified dates. The bond is equivalent to a straight bond plus a Bermudan put option. The puttable bond's yield is lower than a straight bond (the investor is long the put option).

### 10.4.3 Pricing on a trinomial tree

The standard approach (Hull–White, 1994) builds a trinomial tree for the short rate $r(t)$ calibrated to the yield curve. At each node, the bond's value is computed backward; at call dates, the issuer's optimal exercise is determined by comparing the call price with the continuation value. The tree is recombining in the rate dimension if constructed properly (the Hull–White branching).

**Worked example — callable bond.** A 5-year bond, 6% coupon, callable at par after year 2. Under Hull–White with $\kappa = 0.1$, $\sigma = 0.01$, the callable bond's yield is ~7% vs. ~6.5% for a straight bond — the call option costs ~50bp of yield.

## 10.5 Steepeners, Flatteners, and Basis Swaps

### 10.5.1 Steepeners and flatteners

A **steepener** is a swap (or pair of swaps) that profits when the yield curve steepens — e.g., pay fixed on a 2-year swap, receive fixed on a 10-year swap. A **flattener** profits when the curve flattens. These are typically structured as **curve trades** — simultaneous positions in two swaps with different maturities.

### 10.5.2 Basis swaps

A basis swap exchanges floating rates of different types — e.g., 3-month LIBOR vs. 6-month LIBOR, or LIBOR vs. SOFR. The basis (the spread between the two rates) is typically small but nonzero due to credit, liquidity, and tenor differences. Basis swaps are used to hedge or speculate on the basis.

### 10.5.3 Cross-currency swaps

A cross-currency swap exchanges cash flows in two currencies — e.g., pay USD LIBOR, receive EUR EURIBOR, with exchange of notionals at maturity. The pricing involves FX forwards and the interest-rate differential (covered interest parity). Cross-currency basis swaps are used for funding and hedging.

## 10.6 Quanto and Composite Rate Derivatives

### 10.6.1 Quanto rate derivatives

A quanto rate derivative pays based on a rate in one currency but settled in another — e.g., a USD investor receives a coupon based on JPY LIBOR, converted at a fixed FX rate. The quanto adjustment accounts for the correlation between the rate and the FX rate.

### 10.6.2 Composite rate derivatives

A composite rate is a weighted average of multiple rates — e.g., 50% 3m LIBOR + 50% 6m LIBOR. Composite swaps and caps are priced by decomposing into the individual rate components.

## 10.7 The LIBOR Market Model (LMM)

### 10.7.1 Motivation

The LMM is the industry standard for pricing exotic rates products because it:

- Models the **forward LIBOR rates** directly — the quantities that appear in caps, floors, and swaps.
- Calibrates **exactly** to the swaption volatility surface (each swaption is a function of the forward rates).
- Handles **path dependence** (Bermudan exercise, range accruals) naturally via Monte Carlo.
- Captures **correlation** between rates — critical for spread options, CMS, and multi-rate exotics.

### 10.7.2 Model dynamics

The LMM models each forward LIBOR rate $L_i(t) = L(t; T_{i-1}, T_i)$ as a lognormal process under its own forward measure $\mathbb{Q}^{T_i}$:

$$\frac{dL_i(t)}{L_i(t)} = \sigma_i(t)\,dW_i^{T_i}(t),$$

where $W_i^{T_i}$ is a Brownian motion under the $T_i$-forward measure. The drift under the $T_i$-forward measure is zero (the forward rate is a martingale under its own forward measure). The correlation between rates is captured by $\mathrm{Corr}(dW_i, dW_j) = \rho_{ij}$.

For Monte Carlo pricing under the **spot measure** (or terminal measure), the drift is not zero — it is determined by the change of numeraire. The drift of $L_i$ under the spot measure $\mathbb{Q}^0$ is

$$\mu_i(t) = -\sigma_i(t)\sum_{j=\eta(t)}^i \frac{\tau_j \rho_{ij} \sigma_j(t) L_j(t)}{1 + \tau_j L_j(t)},$$

where $\eta(t)$ is the index of the next fixing date and $\tau_j = T_j - T_{j-1}$. This drift term couples all rates — the LMM is a high-dimensional SDE system.

### 10.7.3 Calibration

The LMM is calibrated to the swaption volatility surface by adjusting the volatilities $\sigma_i(t)$ and correlations $\rho_{ij}$. The calibration is typically done in two steps:

1. **Caplet vols:** calibrate the individual rate vols $\sigma_i$ to caplet implied vols (each caplet is a function of one rate).
2. **Swaption vols:** calibrate the correlations $\rho_{ij}$ to swaption implied vols (each swaption depends on multiple rates).

This is a non-linear optimization — typically solved by least-squares or maximum likelihood. The LMM can fit the swaption surface exactly if enough degrees of freedom are available (time-dependent vols and correlations).

### 10.7.4 Monte Carlo pricing

Once calibrated, the LMM is used to price exotic rate derivatives by Monte Carlo:

1. Simulate the forward rates $L_i(t)$ under the chosen measure (spot, terminal, or annuity).
2. At each fixing date, compute the relevant rate (LIBOR, swap rate, CMS rate).
3. Apply the payoff and discount.

Variance reduction is essential — use control variates (vanilla swaptions, caps), antithetic variates, and importance sampling. For Bermudan exercise, use Longstaff–Schwartz or the Andersen–Broadie primal-dual method.

### 10.7.5 Worked example: Bermudan swaption under LMM

A 5y5y Bermudan swaption (option to enter a 5y swap at par on any of 5 annual dates) under LMM. Simulate 10,000 paths of the forward rates, at each exercise date compute the swap rate and the intrinsic value, use LSM to estimate the continuation value, exercise if optimal. The Bermudan swaption price is ~5–15% higher than the European swaption (more exercise opportunities) and ~2–5% lower than the American swaption (discrete vs. continuous exercise).

## 10.8 Multi-Factor Gaussian Models

### 10.8.1 Multi-factor Hull–White

The single-factor Hull–White model assumes all rates are driven by one Brownian motion — too restrictive for spread options and CMS. The multi-factor extension adds $k$ independent factors:

$$dr(t) = \kappa(\theta(t) - r(t))dt + \sum_{i=1}^k \sigma_i dW_i(t),$$

with the short rate $r(t) = x_1(t) + x_2(t) + \cdots + x_k(t) + \varphi(t)$ where each $x_i$ follows an Ornstein–Uhlenbeck process. The model fits the yield curve and can match a few swaption vols, but not the entire surface — the LMM is preferred for exotic rates.

### 10.8.2 Cheyette model

The Cheyette model is a Gaussian HJM model that is Markovian in a finite number of state variables — a compromise between the tractability of Hull–White and the flexibility of LMM. It is used for Bermudan swaptions and callable bonds where LMM is too slow.

## 10.9 Summary

Exotic rate derivatives — CMS, range accruals, callable bonds, steepeners, basis swaps — embed optionality or multi-rate exposure that vanilla swaps lack. CMS options require convexity adjustments for the swap rate's nonlinearity; range accruals decompose into digitals; callable bonds are Bermudan options on the bond price. The LMM is the industry standard for pricing these products — it models forward LIBOR rates directly, calibrates to the swaption surface, and handles path dependence via Monte Carlo. Multi-factor Gaussian models (Hull–White, Cheyette) offer tractable alternatives for lower-dimensional problems.

## 10.10 LMM Calibration and Implementation in Detail

### 10.10.1 Calibration procedure

The LMM calibration is a two-step process:

1. **Caplet calibration:** calibrate the individual rate vols $\sigma_i$ to caplet implied vols. Each caplet is a function of one rate — the calibration is a 1D root-finding problem for each caplet.
2. **Swaption calibration:** calibrate the correlations $\rho_{ij}$ to swaption implied vols. Each swaption depends on multiple rates — the calibration is a high-dimensional optimization problem.

The calibration is typically done by least-squares minimization of the squared differences between model and market implied vols, weighted by vega or bid-ask spread. The optimization is non-convex — multiple local minima may exist.

### 10.10.2 Implementation details

The LMM is implemented by Monte Carlo simulation:

1. **Discretize time:** choose a time grid $0 = t_0 < t_1 < \cdots < t_n = T$ with steps $\Delta t_i$.
2. **Simulate rates:** at each time step, simulate the forward rates $L_i(t)$ using the LMM dynamics under the chosen measure.
3. **Compute payoffs:** at each fixing date, compute the relevant rate (LIBOR, swap rate, CMS rate) and apply the payoff.
4. **Discount:** discount the payoffs to present value.

The simulation uses the **full truncation scheme** or the **predictor-corrector scheme** for the lognormal rates — the full truncation scheme sets negative rates to zero in the drift but keeps them in the diffusion, while the predictor-corrector uses a two-step scheme for better accuracy.

### 10.10.3 Performance

The LMM is computationally intensive — a typical Monte Carlo simulation with 10,000 paths and 100 time steps takes ~seconds to minutes on a modern CPU. For production use, parallelization (multi-core or GPU) is essential — a 100-core cluster can simulate 100× more paths in the same time.

## 10.11 SABR for Swap Rates

### 10.11.1 SABR calibration to swaptions

The SABR model is calibrated to the swaption volatility surface by fitting the SABR formula to each expiry's smile. For each expiry, the SABR parameters ($\alpha, \beta, \rho, \nu$) are calibrated to the market swaption vols at different strikes. The calibration is typically done by least-squares minimization of the squared differences between model and market implied vols.

### 10.11.2 SABR for CMS options

CMS options are priced by the SABR model with a convexity adjustment. The SABR model gives the swap rate's distribution; the CMS rate is a nonlinear function of the swap rate and the annuity — the convexity adjustment accounts for this nonlinearity. The adjusted CMS rate is

$$S_{CMS}^{adj} = S_{CMS} + \text{convexity adjustment},$$

where the adjustment depends on the swap rate vol, the annuity vol, and their correlation.

### 10.11.3 SABR limitations for rates

SABR is a single-rate model — it does not capture the correlation between different rates. For multi-rate exotics (CMS, callable bonds, spread options), a multi-rate model (SABR-LMM or multi-factor SABR) is needed. SABR also has no dynamics — it calibrates to the surface but does not specify the dynamics of the surface over time, which is important for hedging exotics.

## 10.12 Callable and Puttable Bonds in Detail

### 10.12.1 Callable bond pricing on a tree

The callable bond is priced on a Hull–White trinomial tree:

1. **Build the tree:** construct a trinomial tree for the short rate $r(t)$ calibrated to the yield curve.
2. **Backward induction:** at each node, compute the bond's value as the discounted expected future value.
3. **Call decision:** at each call date, compare the call price with the continuation value — the issuer calls if the continuation value exceeds the call price.
4. **Option value:** the callable bond's value is the tree value at the root.

The call decision is the issuer's optimal exercise — the issuer calls when rates fall (bond prices rise) to refinance at lower rates. The callable bond's yield is higher than a straight bond — the investor is short the call option.

### 10.12.2 Puttable bond pricing

The puttable bond is priced similarly — at each put date, the holder decides whether to put the bond back to the issuer. The put decision is the holder's optimal exercise — the holder puts when rates rise (bond prices fall) to reinvest at higher rates. The puttable bond's yield is lower than a straight bond — the investor is long the put option.

### 10.12.3 Make-whole calls

Make-whole calls allow the issuer to call the bond at a price that compensates the investor for the lost future coupons — typically the present value of the remaining cash flows discounted at a benchmark rate (e.g., Treasury + 50bp). Make-whole calls are less punitive to the investor than fixed-price calls — the call price is higher, reflecting the lost upside.

## 10.13 Bermudan Swaption Pricing Methods

### 10.13.1 Tree methods

Bermudan swaptions are priced on a Hull–White trinomial tree — at each exercise date, compare the swaption's intrinsic value with the continuation value and take the max. The tree is calibrated to the yield curve and the swaption vol surface. The tree method is fast and accurate for single-factor models but may not capture the full vol surface dynamics.

### 10.13.2 LSM (Longstaff–Schwartz)

For high-dimensional Bermudan swaptions (e.g., callable bonds with multiple call dates), LSM is used — simulate paths of the short rate or forward rates, regress the continuation value on basis functions of the state, and exercise if optimal. LSM is more flexible than trees but may have higher variance.

### 10.13.3 Forward induction

The Andersen–Broadie forward induction method computes the exercise boundary by forward simulation — it is more efficient than LSM for moderate dimensions and gives tighter error bounds. Forward induction is the standard for callable bonds and Bermudan swaptions in production.

### 10.13.4 PDE methods

For single-factor models (Hull–White), the Bermudan swaption can be priced by a 1D PDE with early-exercise constraints at exercise dates. The PDE is faster than trees for the same accuracy but less flexible for multi-factor models.

## 10.14 Range Accruals in Detail

### 10.14.1 Structure

A range accrual pays a coupon proportional to the number of days (or fixings) that a reference rate stays within a specified range $[L, U]$. For example, a range accrual on 3-month LIBOR pays $c \cdot \frac{n_{in}}{n_{total}}$ where $n_{in}$ is the number of fixings where $L \le L_i \le U$ and $n_{total}$ is the total number of fixings.

### 10.14.2 Pricing

The range accrual is a basket of **digital options** — each fixing's contribution is a digital on whether the rate is in range. For $n$ fixings, the payoff is

$$\text{Payoff} = c \sum_{i=1}^n \mathbf{1}_{L \le L(T_{i-1}; T_{i-1}, T_i) \le U} \cdot \Delta t_i.$$

Each indicator is a digital on the forward rate, priced by the digital formula. The range accrual is the sum of $n$ digital prices — no path dependence beyond the individual fixings (assuming the rate is observed at discrete dates).

### 10.14.3 Variations

- **Digital range accrual:** pays a fixed amount if the rate is in range at each fixing (not proportional to days).
- **Range accrual with knockout:** the note knocks out if the rate exits the range — combines range accrual with barrier.
- **Range accrual on swap rates:** the reference is a swap rate, not LIBOR — requires swaption digitals.

## 10.15 CMS Options Pricing in Detail

### 10.15.1 The convexity adjustment

The CMS rate is a nonlinear function of the discount factors — it is a ratio of a bond price to an annuity. The convexity adjustment accounts for the fact that the expected CMS rate under the risk-neutral measure exceeds its forward value. The adjustment is approximately

$$\text{adj} \approx S_{fwd} \cdot \sigma_S^2 \cdot T_{i-1} \cdot \left(\frac{\text{duration of swap}}{\text{annuity duration}}\right),$$

but the exact formula requires a model for the joint dynamics of rates and annuities — typically the LMM or a multi-factor Gaussian model.

### 10.15.2 LMM pricing

Under LMM, simulate the forward rates, compute the CMS rate at each fixing, apply the payoff. The convexity adjustment emerges naturally from the simulation — no explicit adjustment is needed. The LMM captures the correlation between the swap rate and the annuity, which is critical for accurate CMS pricing.

### 10.15.3 SABR pricing

The SABR model gives the swap rate's distribution; the CMS rate is a nonlinear function of the swap rate and the annuity — the convexity adjustment is computed analytically or by Monte Carlo. The SABR approach is faster than LMM but less accurate for complex CMS structures.

## 10.16 Interest-Rate Exotic Risks

### 10.16.1 Model risk

Interest-rate exotics are sensitive to model choice — the LMM, SABR, and multi-factor Gaussian models give different prices for the same exotic. Model risk is a key concern for CMS, callable bonds, and Bermudan swaptions.

### 10.16.2 Correlation risk

CMS and multi-rate exotics are sensitive to correlation — the correlation between rates affects the CMS convexity adjustment and the spread option prices. Correlation risk is managed by calibrating to the swaption surface (which constrains correlation) and by stress-testing.

### 10.16.3 Volatility risk

Interest-rate exotics have volatility risk — the risk that implied vol moves adversely. This is managed by vega hedging with vanilla options (caps, floors, swaptions).

### 10.16.4 Liquidity risk

Interest-rate exotics are OTC — the market is less liquid than vanilla rates. Exiting a position may be difficult, especially for bespoke structures. Liquidity risk is a key concern for large positions.

## 10.17 The Future of Rates Derivatives: SOFR and Beyond

### 10.17.1 The SOFR transition

The LIBOR-to-SOFR transition is the largest change in financial markets history — trillions of dollars of LIBOR-referencing contracts must be converted to SOFR or fallback rates. The transition affects all interest-rate derivatives — swaps, caps, floors, swaptions, FRAs, and exotics must be repriced with SOFR or the fallback rate.

### 10.17.2 SOFR derivatives

SOFR derivatives are the new standard — SOFR swaps, SOFR caps/floors, SOFR swaptions, and SOFR exotics. The SOFR market is growing rapidly — SOFR futures and options are now the most liquid interest-rate derivatives.

### 10.17.3 Multi-currency RFRs

Other currencies have their own RFRs — SONIA (GBP), €STR (EUR), TONA (JPY). The multi-currency RFR market is developing — cross-currency basis swaps and multi-currency exotics are emerging.

### 10.17.4 The future of rates modeling

The SOFR transition is driving innovation in rates modeling — new models for SOFR dynamics, new calibration methods for the SOFR vol surface, and new exotics for the SOFR market. The rates derivatives market is evolving rapidly — the models and methods covered in this chapter will continue to evolve.

**References:** Hull (2023), Chs. 30–32; Brigo & Mercurio (2006), *Interest Rate Models*, Chs. 6–8; Rebonato (2002), *Modern Pricing of Interest-Rate Derivatives*; Andersen & Piterbarg (2010), *Interest Rate Modeling*; Brace, Gatarek & Musiela (1997), "The market model of interest rate dynamics"; Jamshidian (1997), "Libor and swap market models and measures"; Piterbarg (2010), *Funding Beyond Discounting*.
