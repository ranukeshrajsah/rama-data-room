---
title: "05. CDS Pricing, Upfront Conventions, and Credit Indices"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/05_cds_pricing_upfront_and_indices.md
document_type: document
last_reviewed: 2026-11-30
---
# 05. CDS Pricing, Upfront Conventions, and Credit Indices

## 5.1 Introduction

The credit default swap (CDS) is the canonical credit derivative: the buyer pays a periodic premium for protection against default of a reference entity, receiving a loss payment at default. This chapter develops CDS mechanics, the standard pricing formula under reduced-form models, the market's quote conventions (par spreads vs. upfront points), curve bootstrapping from CDS quotes, CDS indices and their composition, and the practical issues—cheapest-to-deliver, auction settlement, and CVA on CDS itself—that separate textbook formulas from trading reality.

**Canonical references.** Hull, Ch. 31; Brigo & Mercurio, Ch. 11–13; Lando, *Credit Risk Modeling*, Ch. 5; OpenGamma/ISDA CDS model documentation; Markit CDS converter methodology.

## 5.2 CDS Mechanics

### 5.2.1 Contract structure

A CDS references a **reference entity** (corporate, sovereign, financial) and a **reference obligation** (typically a senior unsecured bond, though any deliverable obligation in the standard set works). The protection buyer pays:

- **Premium leg**: running spread $s$ (in bp/annum) on notional $N$, paid quarterly (or semi-annually for some indices) in arrears, plus accrual on default.
- **Protection leg**: at default, pays $N\times LGD$ — the loss on the reference obligation, determined by the ISDA auction (Chapter 5.6).

Maturity is standard: 1Y, 2Y, 3Y, 5Y, 7Y, 10Y (investment grade), 6M–5Y (some HY). The 5Y point is the most liquid and the market's benchmark quote.

### 5.2.2 Payoff and valuation

At default time $\tau$ (if $\tau \le T$), protection buyer receives $N\times LGD$; premium leg stops (with accrual to default date). Value to protection buyer at inception $t$:

$$V_{buyer}(t) = N\left[LGD\int_t^T D(t,u)\bigl(-dQ(t,u)\bigr) - s\sum_{i=1}^{n}\alpha_i Q(t,T_i)D(t,T_i) - s\int_t^T \alpha(u)\bigl(-dQ(t,u)\bigr)D(t,u)\right],$$

where the first term is the protection leg (expected discounted loss), the second the premium leg on survival, and the third the **accrual-on-default** payment (premium earned up to default). The fair spread $s^*$ sets $V_{buyer}=0$:

$$s^* = \frac{LGD\displaystyle\int_t^T D(t,u)\,d(-Q)(u)}{\displaystyle\sum_i \alpha_i Q(t,T_i)D(t,T_i) + \displaystyle\int_t^T \alpha(u)D(t,u)\,d(-Q)(u)}.$$

The denominator is the **risky PV01** (RPV01) — the risky annuity including accrual. Numerator is the protection leg. This is the workhorse formula for all CDS pricing.

### 5.2.3 Deterministic-hazard simplification

With piecewise-constant hazard $h_i$ bootstrapped from market CDS, and assuming recovery at default ($R$ paid at $\tau$), the integrals become sums over hazard intervals. For a single-maturity CDS with flat hazard $h$:

$$s^* \approx \frac{LGD\times h\times \sum_j \alpha_j D_j e^{-h t_j}}{\sum_j \alpha_j D_j e^{-h t_j} + \text{accrual term}} \approx h\times LGD$$

for small $h$ — recovering the credit triangle. Exact computation requires numerical integration or the standard approximation formulas used in production (the "ISDA model" uses a specific integration scheme with piecewise-constant hazard and discount factors).

## 5.3 Quote Conventions: Par Spread vs. Upfront

### 5.3.1 Two quoting styles

CDS trades quote either:

- **Par spread** (investment grade, tight spreads): the running spread itself; upfront = 0.
- **Upfront + running** (distressed names, wide spreads): a points-upfront percentage plus a standard running coupon (typically 100bp or 500bp for HY). The upfront compensates for the difference between the standard coupon and the fair spread.

The upfront is computed from the present value of the CDS at the standard coupon $c$:

$$U = N\times\left[V_{buyer}(c)\right] = N\times RPV01\times(s^* - c)\times(\text{sign}),$$

approximately — more precisely, $U = N\times[(\text{protection leg}) - c\times RPV01]$. For a distressed name with fair spread 2000bp quoted as 500bp running + upfront: upfront ≈ $(2000-500)\text{bp}\times RPV01\times N \approx 15\%\times RPV01\times N$; for 5Y RPV01 ~3.5, upfront ~52% of notional — distressed CDS trade like distressed debt.

### 5.3.2 Points upfront and the standard coupon

Market convention: IG CDS quote par spreads; HY and distressed quote upfront + 500bp running. The standard coupons are 100bp (IG) and 500bp (HY/distressed). The upfront is quoted in points (e.g., "points upfront 25.3" = 25.3% of notional). This convention emerged because wide spreads make running-spread quotes unwieldy and upfronts align CDS pricing with bond pricing conventions.

### 5.3.3 Worked example: upfront calculation

Name with 5Y fair spread 800bp, quoted 500bp running. RPV01 (risky annuity, 5Y, h≈13%) ≈ 3.8. Upfront $= (800-500)\times10^{-4}\times3.8 = 0.03\times3.8 = 11.4\%$ of notional. Buyer pays 11.4% upfront + 500bp running; fair value zero. If spread widens to 900bp, upfront rises to ~15.2% — mark-to-market loss for the protection buyer who paid 11.4%.

## 5.4 CDS Curve Bootstrapping

### 5.4.1 The standard algorithm

Given CDS quotes at maturities $T_1<T_2<\cdots<T_n$ (par spreads or upfronts converted to fair spreads), bootstrap piecewise-constant hazard rates:

1. For $T_1$: solve $h_1$ such that the model CDS price equals market. With flat discount curve and small spreads, $h_1 \approx s_1/(LGD\times RPV01_1)$.
2. For $T_2$: given $h_1$, solve $h_2$ on $(T_1,T_2]$ such that the $T_2$-CDS reprices.
3. Continue recursively; each new pillar adds one hazard rate.

The protection leg integral for CDS maturing $T_n$:

$$PL_n = LGD\sum_{i=1}^{n} h_i \int_{T_{i-1}}^{T_i} D(u) e^{-\sum_{j<i}h_j(T_j-T_{j-1})} e^{-h_i(u-T_{i-1})} du,$$

computed analytically for piecewise-constant $h$ and $D$, or numerically. The premium leg similarly. Standard implementations (ISDA CDS model, OpenGamma Strata) use a specific discretization: premium payments on IMM dates (Mar/Jun/Sep/Dec 20th), quarterly frequency, ACT/360 day count.

### 5.4.2 IMM dates and standardization

CDS contracts have standard coupon dates: March 20, June 20, September 20, December 20 (IMM dates). Premiums accrue from the previous IMM date; new trades settle on the next IMM date with an accrual adjustment. This standardization makes CDS spreads comparable across names and maturities — critical for index construction and curve building.

### 5.4.3 Worked example: two-pillar bootstrap

1Y CDS spread 60bp, 5Y spread 100bp, LGD 60%, flat 2% discount, quarterly premiums. 

- 1Y: $h_1 \approx 0.006/0.6/4.0 = 0.25\%$ → rough; more precisely RPV01_1Y ≈ 0.97, so $h_1 = s_1/(LGD\times RPV01_{prot})$; protection RPV01 ≈ $\int DQ ≈ 0.96$; $h_1 = 0.006/(0.6\times0.96)=1.04\%$? Check credit triangle: $h\approx s/LGD=0.006/0.6=1.0\%$ — yes ~$1\%$.
- 5Y: solve $h_2$ on (1Y,5Y] s.t. 5Y CDS reprices at 100bp. Since 5Y spread > 1Y, $h_2 > h_1$ — upward-sloping hazard curve, typical IG.

## 5.5 CDS Indices

### 5.5.1 Structure

CDS indices reference a fixed portfolio of ~125 names:

- **CDX IG** (US investment grade): 125 North American IG names.
- **iTraxx Europe**: 125 European IG names.
- **CDX HY / iTraxx XO**: high yield and crossover indices.
- **CDX EM**: emerging market sovereigns/corporates.

The index trades as a single instrument with a standard coupon (100bp IG, 500bp HY) and upfront; the index level is quoted as a spread. The portfolio has fixed composition (rebalanced semi-annually) with rules for defaults (name drops out, index factor adjusts).

### 5.5.2 Index vs. single-name pricing

An index CDS is not simply the average of constituent CDS spreads — it embeds **correlation**: the index protection leg pays on *any* default in the portfolio, so its value depends on the joint default distribution. The index spread reflects average hazard plus a diversification benefit (portfolio default risk < sum of single-name risks for a given spread... actually index spread ≈ weighted average single-name spread plus a correlation adjustment). For pricing, the index is treated as a single-name CDS with an "index hazard rate" bootstrapped from index quotes — but tranche pricing (Chapter 08.07) requires the full correlation model.

### 5.5.3 Index mechanics on default

When a constituent defaults, the index continues with a reduced notional (the "index factor" drops by 1/125). The protection buyer receives $LGD/125$ for the defaulted name and the index keeps trading on the remaining names. This is analogous to a tranched product where the index is the "super-senior + mezzanine" combined exposure.

## 5.6 Settlement: Auction and Cheapest-to-Deliver

### 5.6.1 The auction

Upon a credit event, ISDA convenes an auction: dealers submit physical settlement requests and limit-order books; the auction determines a final price for the reference obligation (typically 0–100, e.g., 35 for a defaulted bond trading at 35). Settlement amount $= N\times(100 - auction\ price)/100$, approximating $N\times LGD$. The auction price *is* the recovery for CDS purposes — CDS recovery is auction-determined, not the bond's eventual workout recovery.

### 5.6.2 Cheapest-to-deliver option

The protection buyer may deliver *any* eligible obligation (bonds, loans meeting maturity/priority criteria) into the auction. Rational buyers deliver the **cheapest-to-deliver (CTD)** — the obligation with the lowest post-default price relative to its claim. This option has value: CTD basis can be 1–5 points for names with multiple deliverables, and widens in stress. The auction mechanism partially internalizes this (auction price reflects deliverable basket), but the option remains a model consideration for exotics and wrong-way analysis.

### 5.6.3 Credit events

ISDA defines credit events: bankruptcy, failure to pay, restructuring (with modifications — "modified restructuring" for corporates, "mod-R"), obligation acceleration/default, repudiation/moratorium (sovereigns). The 2014 definitions updated to include asset-package auctions and standardize CTD sets.

## 5.7 CVA on CDS and Wrong-Way Considerations

A CDS itself is a derivative with counterparty risk: the protection *seller* may default before the reference entity does (or simultaneously). The protection buyer faces CVA on the CDS — if the reference entity defaults *and* the protection seller defaults, the buyer may recover only partially. This **CDS-counterparty wrong-way risk** is acute when the protection seller is correlated with the reference entity (e.g., buying protection on a bank from another bank). In 2008, CDS-on-CDS chains amplified systemic risk. Post-crisis, clearing and upfront margins mitigate but don't eliminate this.

## 5.8 Worked Examples

**Example 1 (par CDS).** 5Y CDS on A-rated corp, spread 80bp, LGD 60%. Premium leg RPV01 ≈ 4.4 (risky annuity with h~1.3%). Protection leg ≈ $0.6\times1.3\%\times4.3 ≈ 0.0336$ per unit... fair spread $= 0.0336/4.4 = 76$bp — consistent with 80bp quote given approximations.

**Example 2 (index).** CDX IG trading at 60bp spread. If average constituent spread is 65bp but index is 60bp, the 5bp difference reflects index-level correlation/diversification and technical factors (index demand). Tranche pricing (Chapter 08.07) decomposes this.

**Example 3 (auction).** Defaulted bond auction at 32 → LGD = 68%. CDS protection pays 68% of notional. Bond eventually recovers 40 in workout — the 28-point difference is the CTD/auction option value realized.

## 5.9 Summary

CDS pricing reduces to the protection-leg/premium-leg formula under reduced-form survival probabilities; the market quotes par spreads for IG and upfront+running for distressed; curves bootstrap to piecewise-constant hazard rates on IMM-standardized dates. Indices trade as single instruments but embed portfolio correlation; tranches (Chapter 08.07) expose the correlation structure. Auction settlement and cheapest-to-deliver define realized recovery; CVA on CDS itself is a live wrong-way-risk concern. Chapter 08.06 develops the portfolio correlation models that price index tranches and aggregate credit risk.
