---
title: "Interest-Rate Derivatives I: Swaps, Caps, Floors, and Swaptions"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/05_DERIVATIVES_PRICING/09_IR_DERIVATIVES_SWAPS_CAPS_FLOORS_SWAPTIONS.md
document_type: document
last_reviewed: 2026-11-30
---
# Interest-Rate Derivatives I: Swaps, Caps, Floors, and Swaptions

## 9.1 The Interest-Rate Derivative Landscape

Interest-rate derivatives are the largest and most liquid class of OTC derivatives by notional outstanding. They differ fundamentally from equity derivatives in that the underlying is not a traded asset but a **term structure of interest rates** — a continuum of zero-coupon bond prices $P(t,T)$ for all maturities $T$. The pricing problem is therefore infinite-dimensional: one must model the entire yield curve's evolution, not just a single price process.

The core instruments are:

- **Interest-rate swaps (IRS):** exchange fixed for floating cash flows — the workhorse of rates markets.
- **Caps and floors:** options on interest rates, decomposed into caplets/floorlets — the building blocks of volatility trading.
- **Swaptions:** options to enter into a swap — the volatility instruments for swap rates.
- **FRA (forward rate agreements):** the simplest rate derivative — a forward contract on a single rate.
- **Bond options:** options on zero-coupon or coupon bonds.
- **Exotics:** CMS (constant maturity swaps), range accruals, callable/puttable bonds, Bermudan swaptions, and more (§10).

This chapter covers the vanilla rate derivatives; §10 covers the exotics and the LIBOR market model.

## 9.2 The Term Structure and Forward Rates

### 9.2.1 Zero-coupon bonds and discount factors

The fundamental object is the **discount factor** $P(t,T)$ — the price at time $t$ of $\$1$ paid at time $T$. The **zero-coupon yield** $y(t,T)$ is defined by

$$P(t,T) = e^{-y(t,T)(T-t)} \quad \text{(continuous)} \quad \text{or} \quad P(t,T) = \frac{1}{(1+y(t,T)/m)^{m(T-t)}} \quad \text{(compounded $m$ times/year)}.$$

The yield curve $\{P(t,T)\}_{T \ge t}$ is observed from market instruments (deposits, futures, swaps) and interpolated. The **forward rate** $f(t,T)$ is the instantaneous forward rate:

$$f(t,T) = -\frac{\partial \ln P(t,T)}{\partial T}.$$

The forward rate for a period $[T_1, T_2]$ is

$$F(t; T_1, T_2) = \frac{1}{T_2 - T_1}\left(\frac{P(t,T_1)}{P(t,T_2)} - 1\right) \quad \text{(simply compounded)}.$$

### 9.2.2 LIBOR and the LIBOR market model

LIBOR (London Interbank Offered Rate) is the most common floating rate. The $n$-month LIBOR $L(t; T_1, T_2)$ for period $[T_1, T_2]$ is the simply-compounded forward rate:

$$L(t; T_1, T_2) = \frac{1}{T_2 - T_1}\left(\frac{1}{P(t,T_2)} - \frac{1}{P(t,T_1)}\right) \cdot P(t,T_2) = \frac{P(t,T_1)/P(t,T_2) - 1}{T_2 - T_1}.$$

Wait — the standard definition is

$$L(t; T_1, T_2) = \frac{1}{T_2 - T_1}\left(\frac{P(t,T_1)}{P(t,T_2)} - 1\right).$$

This is the rate that makes a FRA fair: at time $T_1$, the floating leg pays $L(T_1; T_1, T_2) \cdot (T_2 - T_1)$ per unit notional.

The **LIBOR market model (LMM)** models each forward LIBOR rate $L_i(t) = L(t; T_{i-1}, T_i)$ as a lognormal process under its own **forward measure** $\mathbb{Q}^{T_i}$:

$$\frac{dL_i(t)}{L_i(t)} = \sigma_i(t)\,dW_i^{T_i}(t),$$

where $W_i^{T_i}$ is a Brownian motion under the $T_i$-forward measure. The drift under the $T_i$-forward measure is zero (the forward rate is a martingale under its own forward measure) — this is the **numeraire** property that makes LMM tractable. The correlation between rates is captured by correlated Brownian motions.

The LMM is the industry standard for pricing exotic rates products (Bermudan swaptions, callable bonds, range accruals) because it models the rates directly and calibrates exactly to the swaption volatility surface. It is covered in detail in §10 and Brigo & Mercurio (2006).

## 9.3 Interest-Rate Swaps

### 9.3.1 Definition

A plain-vanilla interest-rate swap exchanges fixed cash flows for floating cash flows on a notional $N$. The fixed leg pays $N \cdot K \cdot \Delta t_i$ at each payment date $T_i$; the floating leg pays $N \cdot L(T_{i-1}; T_{i-1}, T_i) \cdot \Delta t_i$ at the same dates. The swap rate $K$ is set so the swap has zero value at inception.

### 9.3.2 Valuation

The value of the floating leg is the difference of discount factors:

$$V_{float} = N\left[P(t,T_0) - P(t,T_n)\right],$$

because the floating payments telescope — each $L(T_{i-1}; T_{i-1}, T_i)\Delta t_i \cdot P(t,T_i)$ equals $P(t,T_{i-1}) - P(t,T_i)$ under the forward measure, and the sum telescopes to $P(t,T_0) - P(t,T_n)$.

The value of the fixed leg is

$$V_{fixed} = N \cdot K \sum_{i=1}^n \Delta t_i \cdot P(t,T_i).$$

The swap rate is

$$K = \frac{P(t,T_0) - P(t,T_n)}{\sum_{i=1}^n \Delta t_i \cdot P(t,T_i)}.$$

This is the **par swap rate** — the fixed rate that makes the swap fair. For a spot-starting swap, $T_0 = t$ (or the next fixing date) and $P(t,T_0) \approx 1$.

**Worked example — 5-year swap.** Suppose the discount factors are $P(t,1) = 0.95$, $P(t,2) = 0.90$, $P(t,3) = 0.85$, $P(t,4) = 0.80$, $P(t,5) = 0.75$ (annual payments, $\Delta t_i = 1$). Then

$$K = \frac{1 - 0.75}{0.95 + 0.90 + 0.85 + 0.80 + 0.75} = \frac{0.25}{4.25} = 0.0588 = 5.88\%.$$

If the fixed rate is set at 5.88%, the swap has zero value. If rates rise (discount factors fall), the floating leg's value increases relative to fixed, and the swap gains value for the fixed payer.

### 9.3.3 Valuation after inception

For an existing swap, the value is

$$V_{swap} = N\left[P(t,T_0) - P(t,T_n) - K\sum_{i=1}^n \Delta t_i P(t,T_i)\right] \quad \text{(payer swap)}.$$

The swap can be valued by discounting each cash flow, or by valuing it as a portfolio of FRAs, or by valuing the fixed leg as a bond minus the floating leg.

### 9.3.4 Swaption parity and the annuity

A payer swaption (right to pay fixed, receive float) is equivalent to a put option on a coupon bond. The swaption's underlying is the swap rate $K$, and the "strike" is the fixed rate $K_{swap}$. The annuity $A = \sum_i \Delta t_i P(t,T_i)$ is the numeraire — the swaption price is

$$V_{swaption} = A \cdot \mathbb{E}^{A}\left[\max(K_{swap} - S, 0)\right] \cdot \text{(payer)} \quad \text{or} \quad A \cdot \mathbb{E}^{A}\left[\max(S - K_{swap}, 0)\right] \cdot \text{(receiver)},$$

where $S$ is the swap rate and $\mathbb{E}^A$ is the expectation under the annuity measure. Under the annuity measure, the swap rate is a martingale and approximately lognormal — this is the basis for the Black (or Bachelier) swaption formula.

## 9.4 Caps and Floors

### 9.4.1 Definition

A **cap** is a portfolio of **caplets** — options on individual LIBOR rates. A caplet with strike $K$ on the rate $L(T_{i-1}; T_{i-1}, T_i)$ pays at time $T_i$:

$$\text{Caplet payoff} = N \cdot \Delta t_i \cdot \max(L(T_{i-1}; T_{i-1}, T_i) - K, 0).$$

A **floor** is a portfolio of **floorlets** paying $\max(K - L, 0)$. Caps and floors are used to hedge floating-rate liabilities/assets or to bet on rate movements.

### 9.4.2 Caplet pricing: Black-76

Under the $T_i$-forward measure, the forward LIBOR $L(t; T_{i-1}, T_i)$ is a martingale. If we assume it is lognormal with volatility $\sigma_L$, the caplet price is the Black-76 formula:

$$C_{caplet} = N \cdot \Delta t_i \cdot P(t,T_i) \cdot \left[F_L N(d_1) - K N(d_2)\right],$$

where $F_L = L(t; T_{i-1}, T_i)$ is the forward LIBOR, $d_{1,2} = \frac{\ln(F_L/K) \pm \tfrac12\sigma_L^2(T_{i-1}-t)}{\sigma_L\sqrt{T_{i-1}-t}}$, and $T_{i-1} - t$ is the time to the rate fixing.

**Worked example — caplet.** $N = 100$M, $\Delta t = 0.25$ (3-month LIBOR), $K = 5\%$, $F_L = 4.5\%$, $\sigma_L = 20\%$, $T_{i-1} - t = 1$ year, $P(t,T_i) = 0.95$. Then $d_1 = (\ln(4.5/5) + 0.5(0.04)(1))/(0.2) = (-0.105 + 0.02)/0.2 = -0.425$, $d_2 = -0.625$. $N(d_1) = 0.335$, $N(d_2) = 0.266$. Caplet $= 100M \times 0.25 \times 0.95 \times [0.045(0.335) - 0.05(0.266)] = 23.75M \times [0.0151 - 0.0133] = 23.75M \times 0.0018 = 42{,}750$. A single caplet on 100M notional is worth ~$43k.

### 9.4.3 Cap/floor parity

A cap and floor on the same rates and strike satisfy

$$C_{cap} - C_{floor} = N\left[P(t,T_0) - P(t,T_n) - K\sum_i \Delta t_i P(t,T_i)\right] = N \cdot A \cdot (S - K),$$

where $S$ is the swap rate and $A$ the annuity. This is the **cap-floor parity** — the difference between a cap and floor is a forward swap (payer if $S > K$, receiver if $S < K$).

### 9.4.4 Volatility quoting

Cap/floor volatilities are quoted in **basis points** (bp) of rate volatility — e.g., a 20% vol on a 3-month LIBOR cap means $\sigma_L = 0.20$ (20% relative), or in **normal vol** (bp/day) for Bachelier. The market quotes **cap vols** (a single vol for the whole cap) and **caplet vols** (individual vols for each caplet), with the cap vol being a weighted average of caplet vols. The **volatility smile** for rates is typically humped around ATM — swaptions and caps show higher implied vol for OTM options on both sides.

## 9.5 Swaptions

### 9.5.1 Definition

A swaption is an option to enter into an interest-rate swap at a fixed rate $K$ on a future date $T_{ex}$. A **payer swaption** gives the right to pay fixed and receive float (equivalent to a put on the swap rate); a **receiver swaption** gives the right to receive fixed and pay float (equivalent to a call on the swap rate).

### 9.5.2 Black swaption formula

Under the annuity measure, the swap rate $S$ is a martingale and approximately lognormal. The payer swaption price is

$$V_{payer} = A \cdot \left[K N(-d_2) - S N(-d_1)\right], \quad d_{1,2} = \frac{\ln(S/K) \pm \tfrac12\sigma_S^2 T_{ex}}{\sigma_S\sqrt{T_{ex}}},$$

where $A = \sum_{i} \Delta t_i P(t,T_i)$ is the annuity (the numeraire), $S$ is the forward swap rate, $\sigma_S$ is the swap rate volatility, and $T_{ex}$ is the time to expiry. The receiver swaption is

$$V_{receiver} = A \cdot \left[S N(d_1) - K N(d_2)\right].$$

**Put-call parity for swaptions:** $V_{payer} - V_{receiver} = A(S - K) = V_{forward swap}$ — the difference between payer and receiver swaptions is a forward swap.

### 9.5.3 Worked example: payer swaption

$S = 4\%$, $K = 4\%$ (ATM), $\sigma_S = 25\%$, $T_{ex} = 1$ year, swap length 5 years, annual payments. The annuity $A = \sum_{i=1}^5 P(t,T_i) \approx 4.5$ (using the discount factors from §9.3.2). Then $d_1 = (0 + 0.5(0.0625)(1))/(0.25) = 0.125$, $d_2 = -0.125$. $N(-d_1) = 0.450$, $N(-d_2) = 0.550$. Payer swaption $= 4.5 \times [0.04(0.550) - 0.04(0.450)] = 4.5 \times 0.04 \times 0.10 = 0.018$ per unit notional — i.e., 1.8% of notional for an ATM 1y5y payer swaption at 25% vol.

### 9.5.4 Swaption volatility surface

Swaptions are quoted by expiry and swap length (e.g., 1y5y, 2y10y, 5y5y). The implied vol varies with both dimensions — the **swaption vol surface**. For a given expiry, vol typically increases with swap length (longer swaps have more rate risk); for a given length, vol has a humped term structure (peaks around 2–5y expiry). The swaption vol surface is the primary calibration target for the LMM and for SABR models of swap rates (§18).

## 9.6 Bond Options

### 9.6.1 Zero-coupon bond options

An option on a zero-coupon bond with strike $K$ (a price, not a yield) has payoff $\max(P(T, T_b) - K, 0)$ at expiry $T$ for a bond maturing at $T_b$. Under the $T_b$-forward measure, $P(t,T_b)/P(t,T)$ is a martingale, and if lognormal with vol $\sigma_P$, the option price is Black-76:

$$C = P(t,T_b)N(d_1) - K P(t,T)N(d_2), \quad d_{1,2} = \frac{\ln(P(t,T_b)/(K P(t,T))) \pm \tfrac12\sigma_P^2 T}{\sigma_P\sqrt{T}}.$$

### 9.6.2 Coupon bond options

Options on coupon bonds are more complex because the bond's price depends on the entire yield curve, not just one rate. They are typically priced by a short-rate model (Hull–White, CIR) or by the LMM with the bond decomposed into zero-coupon bonds.

### 9.6.3 Yield-based options

Some bond options are struck on **yield** rather than price — e.g., an option that pays if the yield exceeds a level. These are priced by transforming the yield payoff into a price payoff using the bond's duration: $\Delta P \approx -D \cdot P \cdot \Delta y$.

## 9.7 The Short-Rate Models

### 9.7.1 Hull–White (extended Vasicek)

The Hull–White model is the industry standard for pricing interest-rate derivatives:

$$dr(t) = \kappa(\theta(t) - r(t))dt + \sigma dW(t),$$

where $\kappa$ is mean reversion speed, $\sigma$ is volatility, and $\theta(t)$ is chosen to fit the initial yield curve exactly. The model is Gaussian — rates can go negative (which became realistic post-2008) — and admits closed-form bond prices:

$$P(t,T) = A(t,T)e^{-B(t,T)r(t)},$$

where $B(t,T) = \frac{1 - e^{-\kappa(T-t)}}{\kappa}$ and $A(t,T)$ is a deterministic function fitted to the curve. The Hull–White model is typically implemented on a **trinomial tree** (Hull–White, 1994) for American/Bermudan options and for callable bonds.

### 9.7.2 CIR (Cox–Ingersoll–Ross)

The CIR model is similar but with square-root volatility:

$$dr(t) = \kappa(\theta - r(t))dt + \sigma\sqrt{r(t)}dW(t),$$

which keeps rates positive (if $2\kappa\theta \ge \sigma^2$) but does not fit the yield curve exactly — $\theta$ is constant, not time-dependent. CIR is used for credit modeling (where negative rates are impossible) and for inflation derivatives.

### 9.7.3 Comparison

Hull–White fits the curve exactly and allows negative rates; CIR keeps rates positive but doesn't fit the curve. For most rates derivatives, Hull–White is preferred; for credit and inflation, CIR or its extensions are used.

## 9.8 Summary

Interest-rate swaps exchange fixed for floating cash flows and are valued by discounting each leg; the swap rate is the par rate that makes the swap fair. Caps and floors are portfolios of options on individual LIBOR rates, priced by Black-76 under the forward measure. Swaptions are options to enter into swaps, priced by the Black swaption formula under the annuity measure. Bond options are priced by short-rate models (Hull–White, CIR) or the LMM. The term structure of interest rates is the underlying — not a single asset — and the choice of numeraire (forward measure, annuity measure, risk-neutral) determines which martingale property makes pricing tractable. The LMM (§10) is the industry standard for exotic rates products.

## 9.8 Interest-Rate Futures and FRAs

### 9.8.1 Forward rate agreements (FRAs)

A FRA is a forward contract on a single interest rate — the simplest interest-rate derivative. A FRA on 3-month LIBOR with strike $K$ pays at the fixing date $T_1$:

$$\text{FRA payoff} = N \cdot \frac{(L(T_1; T_1, T_2) - K)^+}{1 + L(T_1; T_1, T_2)\Delta t} \quad \text{(in arrears)},$$

or equivalently $N \cdot \Delta t \cdot (L - K)^+$ paid at $T_2$. The FRA is the building block for caps and floors — a cap is a portfolio of caplets (FRAs with optionality).

### 9.8.2 Interest-rate futures

Interest-rate futures are exchange-traded contracts on interest rates — e.g., Eurodollar futures on 3-month LIBOR, Treasury futures on bond prices. The futures price is $100 - \text{rate}$ (e.g., a Eurodollar futures at 95.5 implies a rate of 4.5%). Futures are marked-to-market daily — gains/losses are settled daily, reducing counterparty risk.

**Convexity bias:** interest-rate futures have a convexity bias — the futures rate differs from the forward rate because the futures are marked-to-market daily (the margin account earns interest). The bias is approximately $\frac{1}{2}\sigma^2 T_1 T_2$ — small for short maturities but significant for long-dated futures.

### 9.8.3 FRA pricing

The FRA rate is the forward rate — the rate that makes the FRA fair:

$$F_{fra} = \frac{P(t,T_1)/P(t,T_2) - 1}{\Delta t} = L(t; T_1, T_2),$$

the simply-compounded forward LIBOR. The FRA price is zero at inception (the strike is set to the forward rate); subsequently, the FRA value fluctuates with rates.

## 9.9 Bond Options in Detail

### 9.9.1 Zero-coupon bond options

An option on a zero-coupon bond with strike $K$ (a price, not a yield) has payoff $\max(P(T, T_b) - K, 0)$ at expiry $T$ for a bond maturing at $T_b$. Under the $T_b$-forward measure, $P(t,T_b)/P(t,T)$ is a martingale, and if lognormal with vol $\sigma_P$, the option price is Black-76:

$$C = P(t,T_b)N(d_1) - K P(t,T)N(d_2), \quad d_{1,2} = \frac{\ln(P(t,T_b)/(K P(t,T))) \pm \tfrac12\sigma_P^2 T}{\sigma_P\sqrt{T}}.$$

### 9.9.2 Coupon bond options

Options on coupon bonds are more complex because the bond's price depends on the entire yield curve, not just one rate. They are typically priced by a short-rate model (Hull–White, CIR) or by the LMM with the bond decomposed into zero-coupon bonds.

### 9.9.3 Yield-based options

Some bond options are struck on **yield** rather than price — e.g., an option that pays if the yield exceeds a level. These are priced by transforming the yield payoff into a price payoff using the bond's duration: $\Delta P \approx -D \cdot P \cdot \Delta y$.

### 9.9.4 Bond option Greeks

Bond options have **negative convexity** — the price-yield relationship is convex, but the option's gamma changes sign depending on moneyness. A deep ITM call on a bond behaves like a short bond (negative delta); a deep OTM call behaves like a long bond (positive delta). The bond option's delta is the bond's duration times the option's delta — the duration amplifies the interest-rate sensitivity.

## 9.10 Inflation Derivatives

### 9.10.1 Inflation swaps

An inflation swap exchanges fixed for floating inflation — the floating leg pays the realized inflation rate (e.g., CPI) over the swap period. The swap rate is the fixed inflation rate that makes the swap fair — typically the expected inflation rate plus a risk premium.

$$\text{Inflation swap payoff} = N \cdot \left(\frac{CPI(T)}{CPI(0)} - 1 - K_{infl} \cdot T\right),$$

where $CPI(t)$ is the consumer price index at time $t$ and $K_{infl}$ is the fixed inflation rate.

### 9.10.2 Inflation options

Inflation options are options on the inflation rate — e.g., a call on CPI pays if inflation exceeds a strike. They are used for hedging inflation risk in pensions and insurance.

### 9.10.3 Pricing inflation derivatives

Inflation derivatives are priced by a model for the inflation process — typically a mean-reverting process (CIR or Hull–White) for the inflation rate. The inflation swap rate is the forward inflation rate; the inflation option is priced by a model for the inflation rate's dynamics.

## 9.11 Cross-Currency Basis Swaps

### 9.11.1 Definition

A cross-currency basis swap exchanges cash flows in two currencies — e.g., pay USD LIBOR + spread, receive EUR EURIBOR flat. The basis (the spread) reflects the cost of funding in each currency and the demand for currency conversion.

### 9.11.2 Pricing

The cross-currency basis swap is priced by discounting each leg in its own currency and converting at the spot FX rate. The basis is the spread that makes the swap fair — it reflects the interest-rate differential (covered interest parity) plus the basis (the deviation from CIP).

### 9.11.3 Applications

Cross-currency basis swaps are used for:

- **Funding:** a bank borrows in one currency and lends in another — the basis swap hedges the currency risk.
- **Hedging:** a company with EUR revenue and USD costs can swap EUR receipts into USD.
- **Carry trades:** borrowing in low-rate currency, investing in high-rate currency, hedged via cross-currency swap.

## 9.12 The LIBOR Transition: SOFR and Beyond

### 9.12.1 The LIBOR scandal and transition

LIBOR was discredited by the 2012 manipulation scandal and the 2021 cessation — regulators mandated a transition to risk-free rates (RFRs). The transition is the largest change in financial markets history — trillions of dollars of LIBOR-referencing contracts must be converted to RFRs.

### 9.12.2 SOFR (Secured Overnight Financing Rate)

SOFR is the US dollar RFR — the rate on overnight Treasury repo transactions. It is a backward-looking rate (based on actual transactions) rather than a forward-looking rate (based on bank submissions). SOFR is nearly risk-free (secured by Treasury collateral) but lacks a term structure — the market has developed SOFR term rates (forward-looking averages of SOFR futures).

### 9.12.3 Transition challenges

The LIBOR-to-SOFR transition has several challenges:

- **Convexity:** LIBOR is forward-looking (known at the start of the period); SOFR is backward-looking (known at the end) — the transition introduces convexity adjustments.
- **Term structure:** SOFR is an overnight rate — term SOFR rates must be constructed from futures or OIS.
- **Fallbacks:** contracts must specify fallback rates if LIBOR ceases — the fallback language is complex and varies by contract type.
- **Basis:** the basis between LIBOR and SOFR (the credit spread) must be accounted for — the transition changes the economics of existing contracts.

### 9.12.4 Impact on derivatives pricing

The LIBOR transition affects all interest-rate derivatives — swaps, caps, floors, swaptions, FRAs, and exotics must be repriced with SOFR or the fallback rate. The convexity adjustment for LIBOR-SOFR basis is a key modeling challenge — it requires a model for the forward LIBOR-SOFR spread.

## 9.13 Interest-Rate Derivative Hedging

### 9.13.1 Delta hedging

Interest-rate derivatives are hedged by delta-hedging with the underlying rate or bond — the hedge ratio is the derivative's DV01 (dollar value of 01) or PV01 (present value of 01). For a swap, the DV01 is the change in value for a 1bp change in rates; for a swaption, the DV01 is the change in value for a 1bp change in the swap rate.

### 9.13.2 Curve hedging

Interest-rate derivatives are sensitive to the **entire yield curve**, not just one rate — the hedge must account for the curve's shape (level, slope, curvature). Curve hedging uses a portfolio of instruments at different maturities to hedge the curve risk — e.g., a 2s10s steepener hedges the curve's slope.

### 9.13.3 Vega hedging

Interest-rate derivatives have vega exposure to implied vol — hedged with vanilla options (caps, floors, swaptions) or variance swaps. The vega hedge must account for the vol surface — different strikes and maturities have different vols.

## 9.14 Interest-Rate Derivative Risks

### 9.14.1 Interest-rate risk

Interest-rate derivatives are exposed to interest-rate risk — the risk that rates move adversely. This is the primary risk for swaps, caps, floors, and swaptions. Interest-rate risk is managed by delta hedging and curve hedging.

### 9.14.2 Volatility risk

Interest-rate derivatives have volatility risk — the risk that implied vol moves adversely. This is the primary risk for options (caps, floors, swaptions). Volatility risk is managed by vega hedging.

### 9.14.3 Convexity risk

Interest-rate derivatives have convexity risk — the risk that the price-yield relationship is nonlinear. For bonds, convexity is positive (price increases more for rate decreases than it decreases for rate increases); for bond options, convexity can be negative (deep ITM calls behave like short bonds). Convexity risk is managed by gamma hedging.

### 9.14.4 Basis risk

Interest-rate derivatives have basis risk — the risk that the basis between two rates (e.g., LIBOR-SOFR, 3m-6m LIBOR) moves adversely. Basis risk is managed by basis swaps and curve hedging.

**References:** Hull (2023), Chs. 30–32; Brigo & Mercurio (2006), *Interest Rate Models*; Jamshidian (1989), "An exact bond option formula"; Black (1976), "The pricing of commodity contracts"; Hull & White (1990), "Pricing interest-rate derivative securities"; Heath, Jarrow & Morton (1992), "Bond pricing and the term structure of interest rates: a new methodology"; Rebonato (2002), *Modern Pricing of Interest-Rate Derivatives*.
