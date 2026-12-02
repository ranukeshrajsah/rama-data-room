---
title: "11. Funding Value Adjustment (FVA): Mechanics, Curves, and Debate"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/11_funding_value_adjustment.md
document_type: document
last_reviewed: 2026-11-30
---
# 11. Funding Value Adjustment (FVA): Mechanics, Curves, and Debate

## 11.1 Introduction

Funding value adjustment captures the cost of funding the derivatives book at the bank's own funding rates rather than the risk-free rate assumed in standard pricing. It is the most conceptually contested XVA — the subject of a major debate between the "bank funding" school (Piterbarg, Burgard–Kjaer) and the "OIS-flat / collateralized" school (Green, Kenyon–Dennis, and the CSA-discounting tradition). This chapter develops the mechanics, the funding curve construction, the decomposition into MVA/KVA, and the practical desk implementation.

**Canonical references.. Burgard & Kjaer (2011); Piterbarg (2010), "Funding beyond discounting"; Green, Kenyon & Dennis (2014) on funding; Gregory, *The xVA Challenge*; Andersen, Piterbarg & Owen on FVA; Brigo, Morini & Pallavicini on funding.

## 11.2 The Funding Problem in Derivatives Pricing

### 11.2.1 Risk-free vs. funding discounting

Standard derivatives pricing discounts at the risk-free (or OIS) rate, implicitly assuming the bank can borrow and lend at that rate. In reality:

- The bank borrows at its **unsecured funding curve** = OIS + funding spread $s_F$.
- The bank's derivatives exposures are collateralized (VM) or unsecured (residual).
- The funding cost depends on the *sign* and *collateralization* of the exposure.

FVA corrects the risk-free price for this funding reality.

### 11.2.2 The funding account

Following Burgard–Kjaer, decompose the trade value into a collateral account $C(t)$ and an unsecured account $B(t)$:

$$
V(t) = C(t) + B(t).
$$

The unsecured account $B$ earns/pays the funding rate: when $B>0$ (we are net borrowers), we pay $r + s_F^+$; when $B<0$ (net lenders), we receive $r + s_F^-$. The funding spreads $s_F^\pm$ reflect the bank's credit quality and the liquidity of the funding market.

### 11.2.3 The FVA formula

The FVA is the present value of the funding cost on the unsecured account:

$$
\mathrm{FVA} = \mathbb{E}\left[\int_t^T D(t,u)\, \big(s_F^+(u) B^+(u) - s_F^-(u) B^-(u)\big)\, du\right],
$$

where $B^+ = \max(B,0)$, $B^- = \max(-B,0)$. When $s_F^+ = s_F^- = s_F$ and $B \approx V - C$ (the unsecured exposure),

$$
\mathrm{FVA} \approx s_F \cdot \mathbb{E}\left[\int_t^T D(t,u)\, \big(V(u) - C(u)\big)\, du\right].
$$

The term $(V - C)$ is the **unsecured exposure** — the part of the trade value not covered by collateral. This is the key insight: FVA applies only to the *uncollateralized* component.


## 11.3 The Funding Curve

### 11.3.1 Constructing $s_F$

The bank's funding spread $s_F(t,T)$ is bootstrapped from:

- **Senior unsecured bond yields**: the bank's own bonds minus OIS.
- **CDS-implied funding**: the bank's CDS spread approximates the credit component of funding.
- **Deposit rates**: for shorter maturities.
- **Repo/senior secured**: for secured funding (lower spread).

The funding curve is typically upward-sloping (longer-dated funding costs more) and counterparty-specific only through the bank's own credit — it is *not* counterparty-specific (the bank funds at its own curve regardless of who the counterparty is).

### 11.3.2 Funding spread by currency and seniority
n
- **Currency**: USD, EUR, JPY funding spreads differ (liquidity, demand).
- **Seniority**: senior unsecured > subordinated; secured (repo) < unsecured.
- **Term**: longer-dated funding has higher spread (term premium).

### 11.3.3 The "funding benefit" side

When the bank is a net *receiver* of collateral (VM posted to it), it has cheap funding — the collateral earns the CSA rate but the bank's alternative funding cost is higher. This is a **funding benefit** that partially offsets FVA. Symmetrically, when the bank posts VM, it loses funding — an FVA cost. The net collateral funding position determines the sign and size of the funding adjustment.

## 11.4 The Funding Debate

### 11.4.1 The bank-funding view (Piterbarg, Burgard–Kjaer)

The bank's actual cash flows determine funding: the bank borrows/lends at its own curve, so FVA = funding spread × unsecured exposure. This is the "economic" view — it reflects the bank's real cost of capital.

### 11.4.2 The OIS-flat / CSA view (Green, Kenyon–Dennis)

The *hedging* of the exposure happens in a collateralized market: the bank hedges the market risk with collateralized instruments (OIS, futures), and the relevant funding rate for the hedge is OIS. Under this view, the correct discount rate is the **CSA rate** (the collateral rate specified in the CSA), and FVA should be computed on the *difference* between the CSA rate and the bank's funding rate — a much smaller number.

The resolution (Andersen, Piterbarg & Owen 2017; Green): the two views reconcile when you properly account for the *hedging strategy*. If the bank hedges with collateralized instruments, the funding cost is the CSA rate; if it hedges with unsecured instruments, it's the bank's funding rate. The "correct" FVA depends on the hedge — which is why FVA is sometimes called **hedge-dependent**.

### 11.4.3 Practical compromise

Most desks use a **blended approach**:

- Discount at OIS (or CSA rate) for the risk-free value.
- Add FVA on the *unsecured residual* exposure (the part not covered by collateral or hedged collateralized).
- Report MVA and KVA separately.

This avoids double-counting and is consistent with both views in the limit.

## 11.5 FVA Decomposition: MVA and KVA

Following Gregory (*The xVA Challenge*), FVA decomposes into:

$$
\mathrm{FVA} = \mathrm{MVA} + \mathrm{KVA} + \mathrm{FVA}_{\text{unsecured residual}},
$$

- **MVA**: funding cost of segregated IM (cannot be rehypothecated).
- **KVA**: funding cost of regulatory capital (equity cost).
- **FVA residual**: funding cost of the unsecured exposure not covered by collateral or capital.

This decomposition is operationally useful: MVA is driven by margin rules, KVA by capital rules, and the residual by the collateral structure.

## 11.6 Worked Example: FVA for a Swap Book

**Setup.** Bank has $1$bn of 10Y swaps with various counterparties, average unsecured exposure (EE net of VM) = $30$mm, funding spread $s_F = 150$bp.

**FVA estimate:**

$$
\mathrm{FVA} \approx 0.015 \times 30{,}000{,}000 \times 5\text{yr avg life} \approx 2.25\text{mm}.
$$

If the bank can hedge the exposure with collateralized instruments (OIS), the effective funding cost is lower — say the CSA rate is OIS+10bp → FVA ≈ $0.15$mm. The difference ($2.1$mm) is the "hedge-dependent" component — the bank chooses its hedging strategy and bears the corresponding FVA.

**MVA component:** if IM averages $20$mm segregated and funding spread 150bp → MVA ≈ $0.015 \times 20{,}000{,}000 \times 5 \approx 1.5$mm — a large chunk of the total FVA.

**KVA component:** if capital is $100$mm at 10% cost of equity → KVA ≈ $0.10 \times 100{,}000{,}000 \times 5 \approx 50$mm — potentially the largest component for capital-intensive trades.

## 11.7 Practical Implementation

### 11.7.1 FVA in the XVA stack

FVA is computed alongside CVA/DVA in the XVA engine, using the same exposure profiles but weighting by funding spread instead of default probability. The implementation requires:

- The unsecured exposure profile $B(t) = V(t) - C(t)$ — needs collateral modeling.
- The funding curve $s_F(t,T)$.
- The hedge assumption (collateralized vs. unsecured).

### 11.7.2 FVA sensitivities

FVA carries sensitivities to:

- Funding spread $s_F$ (primary).
- Exposure profile (via $V - C$).
- Collateral terms (CSA rate, rehypothecation).

These are computed by bump-and-revalue on the XVA engine.

### 11.7.3 FVA and balance-sheet management

FVA is fundamentally a *balance-sheet* cost — it depends on the bank's funding position, which treasury manages. The XVA desk provides the FVA calculation; treasury manages the funding curve and the hedge strategy that determines the effective FVA.

## 11.8 Summary

- **FVA** = PV of funding cost on the unsecured exposure $V - C$ at the bank's funding spread.
- The **funding debate** (bank funding vs. OIS-flat) is resolved by recognizing FVA is hedge-dependent.
- **FVA = MVA + KVA + unsecured residual** — the decomposition separates margin, capital, and residual funding costs.
- FVA is computed from the same exposure profiles as CVA but with funding-spread weighting.
- FVA is a balance-sheet cost managed jointly by the XVA desk and treasury.
