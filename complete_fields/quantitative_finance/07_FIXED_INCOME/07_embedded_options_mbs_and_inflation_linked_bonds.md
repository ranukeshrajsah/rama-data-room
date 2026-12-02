---
title: "07. Embedded Options: Callable and Puttable Bonds, Mortgage-Backed Securities, and Inflation-Linked Bonds"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/07_embedded_options_mbs_and_inflation_linked_bonds.md
document_type: document
last_reviewed: 2026-11-30
---
# 07. Embedded Options: Callable and Puttable Bonds, Mortgage-Backed Securities, and Inflation-Linked Bonds

## 7.1 Introduction

Many fixed-income instruments embed options that transfer interest-rate or prepayment risk between issuer and investor. This chapter covers three families: (i) **callable and putable bonds**, where the issuer or holder may redeem early at specified prices; (ii) **mortgage-backed securities (MBS)**, where homeowners' prepayment options create path-dependent cash flows; and (iii) **inflation-linked bonds** (TIPS, linkers), whose cash flows scale with a consumer price index. Each requires extending the vanilla bond mathematics of Chapter 07.01 with option-adjusted valuation, prepayment modeling, and index-ratio mechanics.

**Canonical references.** Fabozzi, *Bond Markets, Analysis, and Strategies* (MBS chapters); Tuckman & Serrat, Ch. 10–11; Brigo & Mercurio, Ch. 7–8; Hull, Ch. 31; Jarrow & Yildirim, "Pricing Treasury Inflation-Protected Securities"; Fabozzi & Mann, *Structured Products*.

## 7.2 Callable and Puttable Bonds

### 7.2.1 Structure and terminology

A **callable bond** gives the issuer the right to redeem the bond at a call price $K_{call}(t)$ (typically par plus a declining premium, or par after a lockout) on specified call dates. Economically, the issuer owns a Bermudan call option on the bond: when rates fall and the bond trades above the call price, the issuer calls and refinances cheaper. The investor is therefore short the call option.

A **putable bond** gives the *holder* the right to sell back at $K_{put}$ — the investor owns a put, valuable when rates rise. Putable bonds trade at a premium to option-free bonds; callable bonds at a discount.

The option-free (straight) bond value is $P_{straight} = \sum_i CF_i D(0,t_i)$. The callable bond value is

$$P_{callable} = P_{straight} - C_{embedded},$$

where $C_{embedded}$ is the value of the issuer's Bermudan call option. Equivalently, $P_{callable} = \min\bigl(P_{straight}, K_{call}\bigr)$ at each call date in a no-arbitrage tree (the issuer calls when continuation value exceeds call price).

### 7.2.2 Valuation methods

**Tree/lattice (Hull–White trinomial)**: build a short-rate tree calibrated to the initial curve; at each call date, replace the continuation value by $\min(V_{cont}, K_{call}(t))$ for a callable (issuer minimizes) or $\max(V_{cont}, K_{put})$ for putable. This is exact within the model and standard for Bermudan-style exercise schedules. Chapter 07.04 develops the trinomial construction; the same machinery prices callable bonds.

**Monte Carlo with Longstaff–Schwartz**: simulate rate paths; at each call date estimate continuation via regression. Slower but handles path-dependent coupons (e.g., step-ups after call dates).

**OAS (option-adjusted spread)**: the market quotes callable bonds via OAS rather than YTM because YTM assumes cash flows to maturity, which is wrong when the bond may be called. OAS is the constant spread $s$ added to every point of the risk-free (OIS/swap) curve such that the model price equals market price:

$$P_{mkt} = V_{model}(r_t + s),$$

where $V_{model}$ is computed on a tree/MC with the full call schedule. OAS thus bundles (a) the bond's credit/liquidity spread and (b) the option cost. A callable bond with OAS = 50bp and a straight bond at 50bp spread are "fairly" priced relative to each other. Negative OAS occurs when the embedded option is very valuable or the bond is illiquid.

### 7.2.3 Worked example: callable bond on a tree

3Y 6% annual bond, callable at par on each anniversary after year 1, Hull–White tree ($a=0.05$, $\sigma=1\%$), flat 4% curve. Straight bond: $P = \sum 6e^{-0.04t_i} + 100e^{-0.12} = 5.77+5.54+5.32+90.48=107.11$. On the tree, at each call date the value is capped at 100 — deep-in-the-money calls truncate upside. The callable value might be ~101–103 depending on vol; the embedded call is worth ~4–6 points. If market price is 102, OAS solves $V(s)=102$; if the option-free spread is ~0 (risk-free curve), OAS ≈ +small positive reflecting the option cost already in price.

### 7.2.4 Sinking-fund and make-whole calls

Many corporates have **make-whole calls**: callable at Treasury + fixed spread rather than par, making exercise unlikely unless rates fall dramatically. These are less option-valuable and priced with the same tree but a rate-dependent strike $K(t) = P_{TSY}(t) + s_{mw}$. Sinking funds (scheduled partial redemptions) reduce optionality by shrinking the outstanding balance.

### 7.2.5 Tax and regulatory effects on callable bonds

Taxable investors face call risk asymmetrically: issuers call when rates fall, forcing reinvestment at lower yields — the "reinvestment risk." Municipal callable bonds add tax-exemption asymmetries. These affect the *required* spread investors demand and hence the OAS, but not the mechanical valuation.

## 7.3 Mortgage-Backed Securities

### 7.3.1 Structure

An MBS is a pass-through of mortgage payments: homeowners' monthly payments (interest + scheduled principal + prepayments) flow to bondholders pro-rata. The security's cash flow at month $t$ is

$$CF_t = \text{scheduled interest} + \text{scheduled principal} + \text{prepayment},$$

where prepayment is the fraction of remaining balance repaid early. Agency MBS (Fannie Mae, Freddie Mac, Ginnie Mae) are guaranteed against credit default; the only risk is **prepayment risk** — homeowners refinance when rates fall (rates incentive) or move (turnover).

### 7.3.2 Prepayment models

The prepayment rate is modeled via:

- **CPR (conditional prepayment rate)**: annualized fraction of remaining balance prepaying: $CPR = 1 - (1-SMM)^{12}$, where SMM (single monthly mortality) is the monthly prepayment fraction.
- **PSA (Public Securities Association) model**: standard benchmark — 0.2% CPR month 1, rising 0.2%/month to 6% CPR at month 30, then flat. PSA-100 = the standard vector; PSA-50/150 scale it.
- **Econometric models**: regression-based functions of rate incentive (WAC vs. current mortgage rate), burnout (seasoning), seasonality, and servicer effects. Modern models (e.g., vendor models) use loan-level data.

The prepayment rate $\lambda(r_t)$ depends on the mortgage rate path — when rates fall below the loan's WAC, refinancing accelerates (refi incentive); turnover prepayment is rate-insensitive baseline.

### 7.3.3 Valuation: the option-adjusted framework

An MBS is a portfolio of amortizing mortgages, each with an embedded prepayment option (the homeowner's right to repay at par). Valuation requires:

1. **Interest-rate model**: short-rate (Hull–White) or LMM for the discount/projection curves.
2. **Prepayment model**: maps rate scenario → CPR/SMM path.
3. **Cash-flow engine**: projects scheduled amortization + prepayment under each rate path.
4. **Monte Carlo or tree**: average discounted cash flows across paths.

Under Monte Carlo: simulate $N$ rate paths; for each path, compute monthly cash flows using the prepayment model conditional on that path's rates; discount at path-wise short rates; average. The prepayment option makes cash flows path-dependent — earlier prepayments reduce later balances, so ordering matters; this is why trees struggle (state must include remaining balance) and Monte Carlo dominates for MBS.

**Effective duration/convexity**: computed by bumping the curve ±25bp, re-running the full prepayment+valuation, and differencing — captures the negative convexity of MBS (price appreciation is capped when rates fall because prepayments accelerate, returning principal at par).

### 7.3.4 Negative convexity

MBS exhibit **negative convexity**: when rates fall, prepayments surge, principal returns at par, and the bond's price doesn't rise as much as a non-callable bond; when rates rise, prepayments slow (extension), and price falls more. The prepayment option the investor is short makes MBS returns asymmetric — the opposite of a callable bond's issuer option but similar mechanics. This is why MBS hedging is dynamic and why specified pools (low-rate WAC, fast/slow prepay) trade at different OAS.

### 7.3.5 CMO structures

Collateralized mortgage obligations tranche MBS cash flows by maturity/rate sensitivity: sequential pay (PAC/Z bonds), planned amortization class (PAC) with support tranches absorbing prepayment volatility, and interest-only/stripped structures. PAC bonds have bounded duration if prepayments stay within a band — the support tranches take the volatility. CMO modeling applies the same prepayment machinery but allocates cash flows through a waterfall.

### 7.3.6 Worked example: MBS valuation sketch

$100$ pool, WAC 4.5%, WAM 360 months (30y), current mortgage rate 4.0% (refi incentive), PSA-100 prepayment. Monthly cash flow ≈ interest $0.375 + scheduled principal ~$0.10 + prepayment (SMM≈0.5–1% early) ~$0.5–1.0 → total ~$1.0–1.5/month initially. At flat 4% discount, price ≈ par by construction for agency MBS at issuance. If rates fall to 3%, prepayment jumps to PSA-300 (18% CPR): cash flows accelerate, price rises only to ~103–105 (negative convexity caps it); a non-callable 30y bond would rise to ~115. The 10-point difference is the prepayment option value.

## 7.4 Inflation-Linked Bonds

### 7.4.1 Mechanics: TIPS and linkers

US TIPS and UK index-linked gilts pay cash flows scaled by an **index ratio**:

$$IR(t) = \frac{CPI(t_{ref})}{CPI_{base}},$$

where $CPI(t_{ref})$ is the CPI for the reference date (typically 3 months lagged) and $CPI_{base}$ the CPI at issuance. Principal at maturity is $100\times IR(T)$; coupons are $c\times IR(t_i)\times 100$. The 3-month lag creates a known-vs-unknown inflation exposure: near-term cash flows are almost known (CPI already published), long-dated flows carry inflation uncertainty.

**Deflation floor**: TIPS guarantee principal repayment ≥ original par at maturity (the "deflation floor" embedded option, valuable in deflation scenarios — post-2008 it traded at a premium).

### 7.4.2 Valuation: real vs. nominal decomposition

The Fisher equation links nominal and real rates:

$$1 + y_{nom} \approx (1 + y_{real})(1 + \pi),$$

so a linker is equivalently valued by discounting real cash flows at real (inflation-adjusted) rates. Two approaches:

1. **Real-rate discounting**: strip inflation expectations from nominal yields to get real yields; discount real cash flows (fixed in real terms) at real rates; convert back via expected CPI path. Requires a model for the CPI/inflation process.
2. **Nominal discounting of indexed cash flows**: project CPI forward using an inflation curve (inflation swaps quote forward inflation rates $\pi(0,T)$); compute nominal cash flows $CF_i \times \pi(0,t_i)/\pi_{base}$; discount at nominal OIS. This is the market-standard "inflation curve" approach.

### 7.4.3 Inflation curve construction

Inflation swaps exchange fixed rate $K$ vs. realized CPI inflation $\frac{CPI(T)}{CPI(0)} - 1$. Zero-coupon inflation swaps quote the breakeven inflation rate $\pi(0,T)$ directly: the fixed leg pays $K$, the inflation leg pays realized inflation. Bootstrapping the inflation curve from ZC inflation swaps gives the market's inflation expectations; year-on-year (YoY) swaps give seasonal/forward inflation. Linker yields minus nominal yields of matched maturity give **breakeven inflation** — the market-implied inflation compensation including risk premium.

### 7.4.4 Inflation modeling: Jarrow–Yildirim and extensions

For pricing inflation options (inflation caps/floors, YoY options) and exotics, stochastic inflation models are needed. The **Jarrow–Yildirim (2003)** model specifies:

- Nominal short rate $r_t$ and real short rate $r^R_t$ as correlated diffusions (typically Hull–White/CIR for each).
- Inflation index $I_t$ following $dI_t/I_t = (r_t - r^R_t)dt + \sigma_I dW^I_t$ — inflation is the wedge between nominal and real rates.

This three-factor (or two-factor + inflation) model prices inflation caps/floors, YoY inflation swaps, and linkers consistently. Calibration: nominal and real curves from market; inflation vol from inflation option prices; correlation from joint dynamics. Alternative models (Mercurio's, Hunt–Kennedy) use different inflation specifications; the choice affects wing prices of inflation options.

### 7.4.5 Worked example: TIPS valuation

10Y TIPS, coupon 0.5%, current CPI index ratio 1.05, real yield 1.8%, expected inflation 2.3%/yr. Real cash flows: $0.5\times IR$ annually + $100\times IR$ at maturity, discounted at real rate. Or nominal approach: projected CPI grows at 2.3%; nominal cash flows $= CF_{real}\times(1.023)^t/1.05$; discount at nominal ~4.1% (real 1.8% + inflation 2.3%). Breakeven check: nominal yield − real yield ≈ 2.3% = market inflation expectation. A 10bp rise in real yields cuts price ~7.5 points (duration ~7.5); a 10bp rise in inflation expectations raises nominal cash flows ~equivalent offset — linkers hedge inflation, not real-rate risk fully (duration remains).

### 7.4.6 Linker duration and risk

Linkers have duration like nominal bonds (sensitivity to real yields) but their cash flows inflate, providing inflation protection. KRD-style decomposition separates real-rate duration, inflation-duration (sensitivity to breakeven shifts), and curve risk. For ALM, linkers are the standard hedge for inflation-linked liabilities (pensions, infrastructure).

## 7.5 Summary

Embedded options transform vanilla bond math into contingent-claim problems. Callable/putable bonds are Bermudan options valued on calibrated trees with OAS as the market's summary quote; MBS add prepayment-driven path dependence requiring Monte Carlo with rate-contingent prepayment models and exhibit negative convexity; inflation-linked bonds scale cash flows by index ratios, valued via real-rate discounting or nominal discounting of CPI-projected flows, with stochastic inflation models (Jarrow–Yildirim) for options. All three feed the term-structure models of Chapter 07.05 into production pricing engines. Chapter 07.08 addresses portfolio immunization and the empirical properties of the term structure including negative-rate regimes.
