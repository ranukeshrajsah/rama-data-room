---
title: "02. The XVA Family: CVA, DVA, FVA, MVA, and KVA — Definitions and Replication"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/02_xva_definitions_and_replication.md
document_type: document
last_reviewed: 2026-11-30
---
# 02. The XVA Family: CVA, DVA, FVA, MVA, and KVA — Definitions and Replication

## 2.1 Introduction

Counterparty credit valuation adjustments (XVA) extend the risk-free valuation of a derivatives portfolio to a *funding- and default-aware* valuation. The risk-free price $V$ is replaced by an adjusted price

$$
\Pi = V - \mathrm{CVA} + \mathrm{DVA} - \mathrm{FVA} - \mathrm{MVA} - \mathrm{KVA} + \cdots
$$

where each adjustment is the present value of an expected cost or benefit stream. The sign convention matters and differs across desks and textbooks: we adopt the convention that **CVA, FVA, MVA, KVA reduce value and DVA increases it** (i.e., DVA is a benefit from our own possible default). This chapter defines each XVA precisely, gives the replication argument that justifies it, and states the replication portfolios. Chapters 09.03–09.12 develop exposure modeling, collateral, margining, wrong-way risk, capital, desk operations, and hedging in depth.

**Canonical references.** Gregory, *The xVA Challenge* (2015) and *Counterparty Credit Risk*; Burgard & Kjaer (2011), "Partial differential equation representations of derivatives with bilateral counterparty risk and funding costs"; Piterbarg (2010), "Funding beyond discounting"; O'Kane (2011), *Modelling Single-name and Multi-name Credit Derivatives*; Brigo & Morini (2013) on XVA arbitrage; ISDA/BCBS documentation on capital and margining.

## 2.2 Counterparty Valuation Adjustment (CVA)

### 2.2.1 Definition

CVA is the expected discounted loss from counterparty default over the life of the portfolio:

$$
\mathrm{CVA}(t) = \mathrm{LGD}_C \int_t^T \mathbb{E}\!\left[ D(t,u)\, \mathrm{EE}_C(u)\, d\mathbb{P}_C(\tau_C \in du) \right],
$$

where $\mathrm{LGD}_C = 1 - R_C$ is the loss-given-default of the counterparty, $D(t,u)$ is the discount factor, $\mathrm{EE}_C(u) = \mathbb{E}[\max(V(u),0) \mid \mathcal{F}_t]$ is the expected exposure, and $d\mathbb{P}_C$ is the counterparty's default probability density. In practice the integral is discretized over a simulation grid:

$$
\mathrm{CVA} \approx \mathrm{LGD}_C \sum_i \mathbb{E}\!\left[ D(t,t_i)\, \max(V(t_i),0)\, \mathbb{1}_{\{\tau_C \in (t_{i-1},t_i]\}} \right].
$$

Equivalently, with the survival-probability form:

$$
\mathrm{CVA} = \mathrm{LGD}_C \sum_i \mathbb{E}\!\left[ D(t,t_i)\, \max(V(t_i),0) \right] \left( Q_C(t_{i-1}) - Q_C(t_i) \right),
$$

where $Q_C(t) = \mathbb{P}(\tau_C > t)$ is the counterparty survival curve bootstrapped from CDS spreads. The second form is the workhorse of desk implementations: it separates *market* simulation (the exposure distribution of $V$) from *credit* data (the default curve $Q_C$).

### 2.2.2 Economic interpretation

CVA is the price of the *protection we implicitly sell* to the counterparty: if they default while the trade is in our favor, we recover only $R_C$ of the positive value. It is charged to the trading desk as a cost of doing business and is a real cash cost only through wrong-way hedging losses and capital consumption; the "payment" is embedded in the bid-offer and the funding of the hedge.

### 2.2.3 Unilateral vs. bilateral

Unilateral CVA ignores our own default. Bilateral CVA includes the possibility that *we* default first, which truncates the counterparty's exposure to us (Chapter 09.03). The bilateral formula nests unilateral as a special case.

## 2.3 Debit Valuation Adjustment (DVA)

### 2.3.1 Definition

DVA is the benefit arising when *we* default while the portfolio has negative value to us — our creditors cannot claim more than the recovery, so we effectively walk away from $\mathrm{LGD}_{\text{own}} \times \max(-V, 0)$:

$$
\mathrm{DVA}(t) = \mathrm{LGD}_{\text{own}} \sum_i \mathbb{E}\!\left[ D(t,t_i)\, \max(-V(t_i),0) \right] \left( Q_{\text{own}}(t_{i-1}) - Q_{\text{own}}(t_i) \right).
$$

Our own default curve $Q_{\text{own}}$ is bootstrapped from our own CDS spreads (or estimated from bond spreads, equity vol, and structural models when CDS are unavailable).

### 2.3.2 The DVA controversy

DVA is *our own credit* — profits when our credit *worsens*. Under IFRS 9 (and earlier under IAS 39), own-credit DVA gains on our liabilities are excluded from P&L (recognized in OCI) to prevent procyclical "we get richer as we approach default" accounting. Most dealers compute bilateral DVA for pricing but manage it conservatively. Some argue DVA should not be recognized at all because own-default is not hedgeable in the relevant sense — see Brigo & Morini (2013) for the arbitrage critique. We treat DVA as part of the XVA stack but flag its accounting treatment as institution-specific.

### 2.3.3 Bilateral symmetry

The full bilateral adjustment (sometimes called bilateral CVA/DVA) can be written per netting set as

$$
\mathrm{XVA}_{\text{bilat}} = \mathrm{LGD}_C \cdot \mathrm{EE}^{\text{C-first}} - \mathrm{LGD}_{\text{own}} \cdot \mathrm{EE}^{\text{own-first}},
$$

where each expected exposure is computed conditional on who defaults first. The "first-to-default" allocation uses simulation: in each path, compare $\tau_C$ and $\tau_{\text{own}}$ sampled from their respective curves; the exposure that matters is that of the party who defaults *second* (the surviving exposure at the first default time, plus the gap-risk period). This is the BCBS-consistent treatment and is implemented in Chapter 09.03.

## 2.4 Funding Value Adjustment (FVA)

### 2.4.1 The funding problem

The risk-free valuation assumes cash can be borrowed and lent at the risk-free rate. In practice, the bank funds its derivatives book at its own funding spread $s_F$ over risk-free (or pays the counterparty's funding via collateral mechanics). FVA captures the cost of funding the *unsecured* component of the derivatives value.

Following Burgard & Kjaer and Piterbarg, write the value process as the sum of a collateral account $C(t)$ (posted/received VM + IM) and an unsecured borrowing/lending account $B(t)$:

$$
V(t) = C(t) + B(t), \qquad dB(t) = (r + s_F^+ )B^+(t)\,dt - (r + s_F^-)B^-(t)\,dt + \text{cash flows},
$$

where $s_F^+$ is the borrowing spread when $B>0$ (we owe) and $s_F^-$ the lending spread when $B<0$ (we are owed). The **funding value adjustment** is

$$
\mathrm{FVA} = \mathbb{E}\!\left[ \int_t^T D(t,u)\, s_F(u)\, \big(B^+(u) - B^{-}(u)\big)\, du \right],
$$

with the sign such that positive net borrowing costs reduce value. In the common simplification $s_F^+ = s_F^- = s_F$,

$$
\mathrm{FVA} \approx s_F \cdot \mathbb{E}\!\left[ \int_t^T D(t,u)\, V(u)\, du \right] \cdot \frac{1}{1}\ \text{(unsecured component)}.
$$

A widely used desk approximation is the **FVA ≈ funding spread × expected positive exposure-duration** or, more precisely, integration over the expected *unsecured* funding need, which is the exposure net of collateral held:

$$
\mathrm{FVA} \approx \int_t^T D(t,u)\, s_F(u)\, \mathrm{EE}^{\text{unsecured}}(u)\, du.
$$

### 2.4.2 FVA components: MVA and KVA

FVA decomposes into **margin value adjustment (MVA)** — the funding cost of posting initial margin (segregated, cannot be rehypothecated, hence earns no interest offset) — and **capital value adjustment (KVA)** — the cost of funding the regulatory capital the trade consumes (Chapter 09.12). This decomposition is due to Gregory (*The xVA Challenge*, 2015):

$$
\mathrm{FVA} = \mathrm{MVA} + \mathrm{KVA} + \mathrm{(unsecured funding on residual exposure)}.
$$

### 2.4.3 The funding curve debate

Whether to use the bank's *own* funding curve or the *counterparty's* is contested. The bank-funding view (Piterbarg) says we fund our own exposures at our own spread. The "OIS-flat" or "CSA discounting" view (Green, Kenyon & Dennis) argues that the *hedging* of the exposure happens in a collateralized market and the relevant funding is the collateral rate. Modern practice uses a **blended approach**: discount at OIS (or the CSA rate), add FVA on the unsecured residual, and treat MVA/KVA separately. Chapter 09.11 develops the mechanics.

## 2.5 Margin Value Adjustment (MVA)

MVA is the funding cost of posting initial margin that is segregated and therefore cannot be rehypothecated to fund the position. For each unit of IM posted over $[t,T]$, the bank loses the spread between its funding cost and the (typically OIS) return on segregated cash:

$$
\mathrm{MVA} = \mathbb{E}\!\left[ \int_t^D D(t,u)\, s_F(u)\, \mathrm{IM}(u)\, du \right],
$$

where $\mathrm{IM}(u)$ is the expected initial margin requirement and $s_F$ the bank's unsecured funding spread (the opportunity cost of segregated cash that earns only the risk-free/segregation rate). MVA is *always positive* — it is a pure cost — and can dominate CVA for large cleared or margined portfolios. It is the primary driver behind the "margin costs kill the trade" economics of uncleared derivatives.

## 2.6 Capital Value Adjustment (KVA)

KVA is the cost of funding the *regulatory capital* consumed by the trade over its life:

$$
\mathrm{KVA} = \mathbb{E}\!\left[ \int_t^T D(t,u)\, s_K(u)\, \mathrm{K}(u)\, du \right],
$$

where $\mathrm{K}(u)$ is the required capital (e.g., SA-CCR RWA or IMM capital) and $s_K$ the bank's cost of equity (or hurdle rate) minus the risk-free rate. KVA is the XVA that makes the *regulatory* cost of the trade explicit: a trade can be CVA-neutral yet deeply KVA-negative if it consumes expensive capital. KVA is controversial because it double-counts with FVA if the funding spread already reflects capital costs — the resolution (Gregory) is that FVA uses the *debt* funding spread on the unsecured exposure while KVA uses the *equity* cost of capital, and they are distinct balance-sheet resources.

## 2.7 Other Adjustments

- **ColVA / MVA variants**: collateral valuation adjustment for non-cash collateral and wrong-way collateral.
- **Contingent funding (CFA)**: cost of contingent liquidity facilities (e.g., committed credit lines supporting securitizations).
- **SVA (slippage / supervision)**: not standardized.
- **RVA (regulatory valuation adjustment)**: the adjustment regulators apply to prudent-valuation frameworks — related to but distinct from desk XVA.

The canonical desk stack is therefore $\mathrm{CVA} - \mathrm{DVA} + \mathrm{FVA} + \mathrm{MVA} + \mathrm{KVA}$ subtracted from risk-free value, with FVA sometimes reported net of its MVA/KVA decomposition.

## 2.8 The Replication Argument

### 2.8.1 Why XVA is not "just" an expected loss

A naive view prices CVA as the expected loss $\mathrm{LGD}\,\mathbb{E}[\max(V,0)\mathbf{1}_{\text{default}}]$ and stops. The replication argument shows this is incomplete: the XVA must be *replicable* by traded instruments, which forces specific discounting, collateral, and funding treatment.

Consider a single counterparty trade with value $V(t)$, collateralized by VM. The bank's hedged position replicates the claim $V(t) - \mathrm{CVA}(t)$. The replicating portfolio consists of:

1. The underlying market hedge for $V$ (FRAs/swaps/options as needed).
2. A **defaultable zero-coupon bond** or CDS position replicating the counterparty's defaultable claim: long $\mathrm{LGD}$ notional of protection, or equivalently short a defaultable bond with the counterparty's credit quality, of maturity matching the exposure profile.
3. The collateral account earning/paying the CSA rate.
4. The unsecured funding account at the bank's funding spread.

The cost of assembling this portfolio *is* the XVA. Because the defaultable claim must be discounted at a rate consistent with its own credit risk, the CVA integral emerges with the counterparty's survival curve $Q_C$ weighting the exposure — not simply discounted at risk-free. This is why CVA uses $Q_C$ (default probabilities) and the exposure profile jointly.

### 2.8.2 The Burgard–Kjaer PDE

Burgard & Kjaer (2011) formalized the replication with a PDE. For a trade with value $V(t,S)$ depending on market factor $S$, collateral $C$, and borrowing $B$, with $V = C + B$ and funding spread $s_F$, the pricing equation is

$$
\frac{\partial V}{\partial t} + \mathcal{L}V + \frac{\partial V}{\partial S}(rS) - rV - s_F B + \lambda_C (R_C - 1)\max(V,0) + \lambda_B (R_B - 1)\max(-V,0) = 0,
$$

where $\mathcal{L}$ is the risk-neutral generator, $\lambda_C,\lambda_B$ the default intensities of counterparty and bank, and $R_C,R_B$ recoveries. The last two terms are the CVA and DVA contributions; the $s_F B$ term is FVA. Solving this PDE with appropriate boundary conditions yields the XVA-inclusive price directly — the analytic backbone behind the Monte Carlo implementations used on desks.

### 2.8.3 Hedging the replication portfolio

Each XVA maps to a hedge instrument:

| XVA | Hedge instrument | Risk driver |
|---|---|---|
| CVA | CDS on counterparty (or index CDS) | Counterparty credit spread, exposure |
| DVA | CDS on own credit (or own bonds) | Own credit spread |
| FVA | FRA/OIS on funding spread; own debt issuance | Funding spread |
| MVA | OIS/FRAs on IM funding; collateral optimization | IM level, funding spread |
| KVA | Not directly hedgeable; managed via balance-sheet | Capital requirement |

The imperfect correlation between the exposure profile and the credit spread — wrong-way risk — is the central hedging difficulty (Chapter 09.08, 09.13).

## 2.9 Worked Example: A 5-Year IR Swap CVA

**Setup.** Bank enters a 5Y pay-fixed swap with counterparty $C$ (BBB, 5Y CDS spread 150bp, recovery 40%). Notional $100$mm. We simulate the exposure profile (Chapter 09.04) and obtain expected exposure EE(t) at annual grid points; assume a par swap so EE starts low, peaks mid-life.

**Exposure profile (expected exposure, $\times 10^6$):**

| Year | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| EE | 1.8 | 3.4 | 4.6 | 5.1 | 4.2 |

**Counterparty survival:** 5Y CDS 150bp, hazard $\lambda \approx s/(1-R) = 0.015/0.6 = 0.025$ (2.5%). Annual default probabilities $\approx \lambda e^{-\lambda t}$.

**CVA estimate:**

$$
\mathrm{CVA} \approx 0.6 \sum_{i=1}^{5} D(t_i)\, \mathrm{EE}(t_i)\, \lambda e^{-\lambda t_i}.
$$

Using $D \approx 0.97$ flat and $\lambda = 0.025$:

$$
\mathrm{CVA} \approx 0.6 \times 0.025 \times 0.97 \times (1.8 + 3.4\cdot0.975 + 4.6\cdot0.951 + 5.1\cdot0.928 + 4.2\cdot0.905)
$$
$$
\approx 0.6 \times 0.025 \times 0.97 \times 17.0 \approx 0.247\ \text{mm} = 247\text{bp of notional... }
$$

More precisely: $0.6 \times 0.025 \times 0.97 \times 17.0 \approx 0.247$ million = **$247$k on $100$mm notional**, or about 25bp of notional — a material charge for a single-name BBB counterparty.

**DVA** (our own CDS 80bp, $\lambda_{\text{own}} = 0.0133$, our expected negative exposure symmetric ≈ EE):

$$
\mathrm{DVA} \approx 0.6 \times 0.0133 \times 0.97 \times 17.0 \approx 0.132\ \text{mm}.
$$

**Net CVA–DVA** $\approx 115$k. The bank charges the desk this net amount over the life, or upfront as a charge.

## 2.10 Sensitivities: The XVA Greeks

XVA is not a static number; it carries Greeks. Define the **XVA sensitivities**:

- $\partial \mathrm{CVA}/\partial s_C$: CVA sensitivity to counterparty credit spread — the primary hedge ratio for CDS hedging.
- $\partial \mathrm{CVA}/\partial \sigma$: exposure volatility sensitivity (more vol → fatter EE tails → higher CVA).
- $\partial \mathrm{CVA}/\partial \text{correlation}$: wrong-way correlation sensitivity.
- $\partial \mathrm{MVA}/\partial s_F$: MVA funding-spread sensitivity.

These are computed by bump-and-revalue or algorithmic differentiation (AAD) on the same Monte Carlo engine that prices the trade — Chapter 09.13 develops the full sensitivity framework.

## 2.11 Regulatory and Accounting Context

- **IFRS 9 / ASC 815**: CVA is recognized in P&L; own-credit DVA on liabilities in OCI.
- **Prudent valuation (CRR Art. 34, 105)**: regulators require valuation adjustments including CVA-type prudent-valuation reserves, independent of desk XVA.
- **Capital**: CVA is charged under the CVA risk capital framework (Basel III, FRTB-CVA); SA-CCR/IMM cover the exposure side. Chapter 09.09 details.
- **Margin rules**: uncleared margin (UMR) drives MVA; cleared trades move exposure to CCPs with their own CVA treatment.

## 2.12 Summary

XVA decomposes the risk-free derivatives price into a stack of credit, funding, margin, and capital adjustments, each with a precise replication argument:

$$
\Pi = V - \underbrace{\mathrm{CVA}}_{\text{counterparty default}} + \underbrace{\mathrm{DVA}}_{\text{own default benefit}} - \underbrace{\mathrm{FVA}}_{\text{unsecured funding}} - \underbrace{\mathrm{MVA}}_{\text{IM funding}} - \underbrace{\mathrm{KVA}}_{\text{capital funding}}.
\]

The adjustments are computed from three inputs: the **exposure profile** (EE/PE over time, Chapter 09.04–09.05), the **credit curves** (counterparty and own survival, Chapter 09.03), and the **balance-sheet costs** (funding spread, margin, capital). The replication argument ties each term to a hedgeable instrument and gives the Burgard–Kjaer PDE its XVA terms. The remainder of Division 09 develops each component and its management in depth.
