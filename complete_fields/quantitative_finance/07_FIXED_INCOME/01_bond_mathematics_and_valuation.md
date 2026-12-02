---
title: 01. Bond Mathematics and Valuation Fundamentals
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/01_bond_mathematics_and_valuation.md
document_type: document
last_reviewed: 2026-11-30
---
# 01. Bond Mathematics and Valuation Fundamentals

## 1.1 Introduction

Bond mathematics is the arithmetic substrate of fixed-income finance: the conversion of contractual cash-flow streams into prices, prices into yields, and yields into risk exposures. Every downstream discipline—curve construction, duration and convexity analytics, term-structure modeling, derivatives pricing, credit analysis—assumes fluency with the material developed here. The present chapter establishes the notation, the day-count and compounding conventions that determine numerical values, the clean/dirty price decomposition, the general notion of yield, and the working algorithms used in practice. Later chapters (02–08) build yield-curve bootstrapping, risk analytics, stochastic term-structure models, embedded-option valuation, prepayment modeling, inflation-linked instruments, and portfolio immunization on this foundation.

**Canonical references.** Hull, *Options, Futures, and Other Derivatives*, Ch. 3–6; Fabozzi, *Fixed Income Mathematics*; Tuckman & Serrat, *Fixed Income Securities*, Ch. 2–4; Brigo & Mercurio, *Interest Rate Models—Theory and Practice*, Ch. 1–2.

## 1.2 The Basic Instruments

### 1.2.1 Zero-coupon bonds

A zero-coupon bond (ZCB, "strip") pays a single cash flow $F$ at maturity $T$. With price $P$ and time to maturity $t$, the continuously compounded yield $y$ solves

$$P = F e^{-yt} \quad\Longrightarrow\quad y = -\frac{1}{t}\ln\frac{P}{F}.$$

The simple (bond-equivalent) yield is $(F/P - 1)\cdot(\text{frequency})/t$-normalized; the money-market (discount-basis) yield is $(F-P)/P\cdot 1/t$. ZCBs are the primitive objects of curve construction: every coupon bond is, to first order, a portfolio of ZCBs, and every yield curve is a map $P(0,T) = D(0,T)$ from maturity to discount factor.

### 1.2.2 Coupon-bearing bonds

An annual-pay fixed-rate bond with face $F$, coupon rate $c$ (per annum), maturity $T$, and $n$ remaining payments has price

$$P = \sum_{i=1}^{n} cF\, D(0,t_i) + F\, D(0,T),$$

where $D(0,t)$ is the discount factor to time $t$ read off the appropriate curve (risk-free OIS for a collateralized position; risky/synthetic for credit analysis). If the bond was issued at par with coupon equal to the par yield at issue, then $P_{issue} = F$.

Semi-annual payment modifies the sum to $cF/2$ at each $t_i$. Floating-rate notes (FRNs) reset the coupon to a reference rate plus spread each period; absent credit and optionality, an FRN prices near par at reset dates because the coupon stream replicates a floating-rate note funded at par (Section 1.6).

### 1.2.3 Amortizing and structured instruments

Amortizing bonds replace the bullet principal $F$ with a contractual amortization schedule $A_i$ paid alongside coupons on the outstanding balance $B_i$:

$$P = \sum_{i=1}^{n} \bigl(c B_i + A_i\bigr) D(0,t_i), \qquad B_{i+1} = B_i - A_i, \quad B_0 = F.$$

Mortgage-backed securities generalize this with stochastic amortization driven by prepayment; Chapter 07.06 treats that case. Inflation-linked bonds scale cash flows by an index ratio (Chapter 07.07).

## 1.3 Compounding Conventions

All quoted yields must be accompanied by a compounding frequency $m$. The relationship between a periodically compounded yield $y^{(m)}$ and the continuously compounded yield $y$ is

$$\left(1 + \frac{y^{(m)}}{m}\right)^m = e^{y} \quad\Longrightarrow\quad y = m \ln\left(1 + \frac{y^{(m)}}{m}\right),$$

and in the limit $m\to\infty$, $y^{(m)} \to y$. For a discount factor over period $\tau$:

$$D(\tau) = \left(1 + \frac{y^{(m)}}{m}\right)^{-m\tau} = e^{-y\tau}.$$

Market conventions (ISDA/ICMA): US Treasuries and most government bonds use semi-annual compounding for yields; money-market instruments (T-bills, deposits, FRNs) use simple (money-market) yield; swaps use annual or semi-annual fixed-leg compounding against a floating leg that compounds at the index tenor. Cross-currency and structured products often quote continuously compounded rates. Failure to align compounding conventions when comparing yields across markets is a persistent source of basis errors of several basis points.

## 1.4 Day-Count Conventions

The accrual fraction $\alpha(t_0,t_1)$ converting calendar dates to year fractions determines accrued interest, coupon amounts in some markets, and swap floating-leg payments. Principal conventions:

| Convention | Rule | Typical use |
|---|---|---|
| 30/360 (bond basis) | $\alpha = [360(Y_2-Y_1) + 30(M_2-M_1) + (D_2-D_1)]/360$, with $D_1,D_2$ capped at 30 | US corporates, agencies |
| Actual/360 | $\alpha = \text{days}/360$ | Money markets, repos |
| Actual/365 (fixed) | $\alpha = \text{days}/365$ | UK gilts (now SONIA-linked) |
| Actual/Actual (ISMA) | $\alpha = \sum$ coupon-period fractions, split across periods | US Treasuries |
| Actual/Actual (ISDA) | $\alpha = \text{days in leap}/366$ portion + non-leap/365 | Swaps |

For discounting, $D$ depends only on the time-to-cash-flow measured in years; the day count enters through the mapping of payment dates to times $t_i$. When bootstrapping, it is essential to compute $t_i$ with the curve's own day-count convention (typically Actual/365 or Actual/Actual for OIS curves) rather than assuming 30/360.

**Worked example.** A 4% annual bond pays on 15 June. On 1 September (78 days later, 30/360), accrued interest is $0.04F\times 78/360 = 0.008667F$; on Actual/365 it is $0.04F\times 78/365 = 0.008548F$. The dirty price includes accrued; the clean price excludes it.

## 1.5 Clean Price, Dirty Price, and Accrued Interest

Define the ex-coupon (dirty) price as the present value of all remaining cash flows:

$$P_{dirty} = \sum_{i=1}^{n} CF_i\, D(0,t_i).$$

The clean price is

$$P_{clean} = P_{dirty} - AI, \qquad AI = cF\cdot\alpha(t_{prev}, t_{settle}),$$

where $t_{prev}$ is the last coupon date and $\alpha$ uses the bond's day-count convention. Quoted prices in dealer markets are clean prices; settlement amounts are dirty. Around coupon dates there is a discontinuity: just before the coupon the buyer receives the coupon; just after, the cash flow is gone and accrued resets. This induces the well-known "coupon effect" or price "sawtooth" in dirty-price time series.

The yield corresponding to a quoted clean price must be computed against the dirty price: solve $y$ from

$$P_{clean} + AI = \sum_{i=1}^{n} CF_i\, (1+y/m)^{-m t_i}.$$

**Worked example.** A 5% semi-annual bond, $F=100$, maturity 3 years, quoted clean at 98.50, settling 60 days into a 182-day coupon period. Accrued $= 2.5\times 60/182 \approx 0.824$. Dirty price $= 99.324$. YTM solves $99.324 = \sum_{i=1}^{6} 2.5(1+y/2)^{-t_i} + 100(1+y/2)^{-3}$ (approx. $y \approx 5.42\%$ annual compounding).

## 1.6 Yield Measures

### 1.6.1 Yield to maturity (YTM)

The YTM $y$ is the single internal rate of return equating dirty price to discounted contractual cash flows:

$$P_{dirty} = \sum_i CF_i\, d(y, t_i),$$

where $d(y,t)$ uses the bond's compounding convention. YTM is a *single-number summary*, not a term structure: it implicitly assumes all cash flows are discounted at the same rate. For a bullet bond with coupon $c$ and maturity $T$ (annual payments), $P/F = \frac{c}{y}(1 - e^{-yT}) + e^{-yT}$ under continuous compounding.

Approximation formulas (for quick mental math):

$$y \approx \frac{c + (F-P)/t}{(F+P)/2} \quad\text{(current-yield-plus-amortization blend)}.$$

### 1.6.2 Spot vs. YTM yields

The spot rate $s(t)$ is the yield on a ZCB maturing at $t$; the YTM is a weighted average of forward rates along the path implied by the spot curve. Precisely, a coupon bond's price satisfies

$$P = \sum_i CF_i e^{-s(t_i) t_i},$$

and its YTM $y$ satisfies $P = \sum_i CF_i e^{-y t_i}$. The two coincide only for a ZCB or a par bond. Because long-dated cash flows are discounted at higher spot rates when the curve is upward sloping, $y$ lies between the short and long spot rates, weighted by duration contributions.

### 1.6.3 Par yield

The par yield $c(T)$ is the coupon rate making a bond with maturity $T$ price at par:

$$1 = \sum_{i=1}^{n} \frac{c(T)}{m} D(0,t_i) + D(0,T) \quad\Longrightarrow\quad c(T) = m\,\frac{1 - D(0,T)}{\sum_{i=1}^{n} D(0,t_i)}.$$

Par yields are the natural objects quoted in swap markets (the fixed rate of a par swap) and are the inputs to most curve-bootstrap problems. The par curve is smoother than the spot curve because it averages discount factors.

### 1.6.4 Bond-equivalent and effective annual yield

For semi-annual bonds, the bond-equivalent yield is the annualized yield computed by doubling the semi-annual periodic yield; the effective annual yield compounds it: $(1+y/2)^2 - 1$. Comparing yields across markets requires care: a 6% BEY on a US Treasury is roughly 6.09% effective.

## 1.7 Present Value, Future Value, and Discounting

The fundamental valuation identity for a deterministic cash flow $CF$ at time $T$ under a collateralized (OIS) discount curve is

$$PV(0) = CF \cdot D(0,T) = CF \cdot \frac{P(0,T)}{N(0)},$$

where $P(0,T)$ is the ZCB price and $N(0)$ the money-market account. The forward price of a cash flow is $F = CF/D(0,T)$. For stochastic cash flows, valuation requires the risk-neutral expectation discounted along the numéraire: $V_0 = N_0\,\mathbb{E}^{Q^N}\bigl[CF_T/N_T\bigr]$, developed in Chapter 07.05 and the derivatives corpus.

The money-market account evolves as $dN_t = r_t N_t dt$ under the risk-neutral measure; $r_t$ is the *short rate* (instantaneous). The discount factor is $D(t,T) = \mathbb{E}^Q_t\bigl[\exp(-\int_t^T r_s ds)\bigr]$, the central object of every term-structure model.

## 1.8 Risk-Free Rate, Risky Rate, and Credit-Adjusted Discounting

For a defaultable cash flow, risk-neutral pricing discounts at the risk-free rate and multiplies by survival/recovery, or equivalently discounts at a *credit-adjusted* (risky) rate $r + s$ where $s$ is the credit spread. For a zero-recovery defaultable ZCB under deterministic hazard $h$:

$$P_{risky}(0,T) = e^{-(r+h)T},$$

so the credit spread equals the hazard rate under zero recovery, and more generally $s \approx h(1-R)$ for small spreads (Chapter 08.03). In portfolio credit work, "risk-free" discounting of expected losses is standard; expected-loss pricing of a bond uses survival-weighted cash flows:

$$P_{risky} = \sum_i CF_i\, Q(\tau > t_i)\, D(0,t_i) + \int_0^T R\, d\mathbb{Q}(\tau\le t)\, D(0,t),$$

where $\tau$ is default time and $R$ the recovery. Chapter 08 develops this fully.

## 1.9 Day-Count and Compounding in Curve Construction

Bootstrapping (Chapter 07.02) requires a convention stack: calendar → accrual fractions → discount-factor times. The standard practice for OIS and government curves is Actual/365 Fixed (or Act/Act for Treasuries) for the time axis, with discount factors defined at pillar maturities and interpolated. When a swap's fixed leg pays semi-annually, its cash-flow times are $t_i = i/2$ in the swap's own day count; the bootstrapped spot rates must reproduce those payment times exactly.

## 1.10 Price–Yield Relationship and Convexity Preview

Holding cash flows fixed, price is a convex decreasing function of yield:

$$\frac{dP}{dy} < 0, \qquad \frac{d^2P}{dy^2} > 0.$$

Taylor-expanding around yield $y$:

$$\Delta P \approx -D_{mod} P\, \Delta y + \tfrac{1}{2} C P\, (\Delta y)^2,$$

where $D_{mod}$ is modified duration and $C$ convexity (Chapter 07.03). The convexity term is why long-dated bonds outperform duration-matched short-dated ones when yields fall, and underperform when yields rise—the asymmetry that motivates butterfly trades and key-rate-duration hedging.

## 1.11 Worked Examples

**Example 1 (ZCB yield).** A 1-year zero priced at 96.08 has $y = -\ln(0.9608) = 4.00\%$ continuous, or $4.08\%$ simple money-market. The same ZCB at 2 years priced 92.31 gives $y = -\tfrac12\ln(0.9231) = 4.00\%$ continuous—an upward-sloping par curve would produce such prices.

**Example 2 (coupon bond, spot vs YTM).** Curve: $s(1)=3\%, s(2)=3.5\%, s(3)=4\%$ continuous. A 3-year 5% annual bond pays 5, 5, 105:

$$P = 5e^{-0.03} + 5e^{-0.07} + 105e^{-0.12} = 4.852 + 4.662 + 93.181 = 102.695.$$

YTM solves $102.695 = 5\sum e^{-yt_i} + 100 e^{-3y}$, giving $y \approx 4.30\%$, lying between the 1y and 3y spot rates as expected.

**Example 3 (par yield).** With the same curve, a 3y par coupon bond has $c = (1 - e^{-0.12})/(e^{-0.03}+e^{-0.07}+e^{-0.12}) = 0.11308/0.86603 = 13.06\%$? Recompute: $D_1=0.97045, D_2=0.93239, D_3=0.88692$; sum $=2.78976$; $1-D_3=0.11308$; $c=0.11308/2.78976=4.05\%$. The par yield exceeds the 3y spot rate (4.00%) because earlier coupons are discounted at lower rates—a standard result.

## 1.12 Common Pitfalls

1. **Mixing clean and dirty prices** in yield calculations understates YTM.
2. **Ignoring day count** when converting between Act/360 money-market rates and bond-equivalent yields.
3. **Comparing yields with different compounding** across markets without conversion.
4. **Using YTM as a discount rate** for cash flows at other maturities—correct only with the full spot curve.
5. **Forgetting accrued resets** in time-series analytics; use dirty prices for returns, clean prices for quoting.
6. **Assuming par = spot**: par yields are coupon-bearing averages, not zero-coupon rates.

## 1.13 Summary

Bond mathematics reduces valuation to discounting contractual cash flows on a chosen curve, quoting results through standardized yield, price, and day-count conventions. The distinctions between spot, forward, par, and yield-to-maturity rates—and between clean and dirty prices—are the vocabulary in which all subsequent fixed-income modeling is written. Chapter 07.02 turns these prices into curves via bootstrapping; Chapter 07.03 converts prices into risk sensitivities via duration and convexity.
