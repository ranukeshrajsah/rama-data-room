---
title: "06. Netting, Collateral Agreements, and the CSA Framework"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/06_netting_and_collateral_csa_vm_im.md
document_type: document
last_reviewed: 2026-11-30
---
# 06. Netting, Collateral Agreements, and the CSA Framework

## 6.1 Introduction

Netting and collateral are the two contractual mechanisms that reduce CCR. Netting collapses a portfolio of trades into a single close-out amount; collateral exchanges cash or securities to cover current and potential exposure. This chapter develops the CSA (Credit Support Annex) framework in detail: the mechanics of variation and initial margin, the collateral asset hierarchy, rehypothecation and segregation, and the economic consequences for exposure, funding, and XVA.

**Canonical references.** Gregory, *Counterparty Credit Risk*; ISDA 2016 Credit Support Annex and the ISDA/CSA library; Gregory on collateral; BCBS/IOSCO margin rules (2013, 2020); Piterbarg on collateralized pricing.

## 6.2 The Credit Support Annex (CSA)

### 6.2.1 Structure

A CSA is a schedule to the ISDA Master Agreement specifying:

- **Eligible collateral**: which assets can be posted (cash, government bonds, investment-grade corporates, equities) and concentration limits.
- **Valuation agent**: who computes the exposure (usually both parties compute independently; disputes resolved by a third-party valuation agent).
- **Threshold**: the uncollateralized exposure permitted before margin is called (zero under post-crisis rules for covered entities).
- **Minimum transfer amount (MTA)**: the smallest collateral amount that changes hands (typically $250k–$1mm to avoid operational churn).
- **Independent amount (IA)**: additional collateral posted at inception for specific trades or wrong-way names — essentially bespoke IM.
- **Interest rate on cash collateral**: the rate paid on posted cash (typically OIS minus a spread, or the CSA-specified rate).
- **Rehypothecation rights**: whether the receiver can reuse posted collateral.

### 6.2.2 The margining cycle

1. **Valuation date**: both parties compute the portfolio MTM.
2. **Margin call**: if exposure exceeds threshold + MTA, the poster must deliver collateral by the **margin call deadline** (typically T+1 or T+2).
3. **Return**: if collateral exceeds required amount by MTA, the excess is returned.
4. **Dispute resolution**: if valuations differ beyond tolerance, a third-party agent determines the amount.

The operational reality — valuation frequency, call deadlines, settlement lags — means the *effective* MPOR is longer than the contractual 10 days; production MPORs of 10–20 days are common.

## 6.3 Variation Margin (VM) vs. Initial Margin (IM)

### 6.3.1 Variation margin

VM covers the *current* MTM: daily (or more frequent) exchange of collateral equal to the net exposure. VM reduces current exposure to ~zero but leaves MPOR gap risk. VM is typically **rehypothecable** — the receiver can use the collateral to fund its operations — which is why VM is economically valuable beyond pure risk reduction: it provides cheap funding.

### 6.3.2 Initial margin

IM is posted at inception (or when exposure profile changes) to cover *potential future* exposure over the MPOR plus a buffer. IM is **segregated** under post-crisis rules — the receiver cannot rehypothecate it — which is why MVA (the funding cost of segregated IM) is a major XVA component.

### 6.3.3 Independent amount (IA)

IA is bespoke IM for specific trades, wrong-way names, or counterparties that don't fall under the standard UMR. It functions like IM but is negotiated bilaterally rather than model-driven.

## 6.4 Collateral Assets and Haircuts

### 6.4.1 The collateral hierarchy

| Asset | Liquidity | Typical haircut | Concentration limit |
|---|---|---|---|
| Cash (USD/EUR/JPY) | Highest | 0% | None |
| Government bonds (G7) | High | 0.5–2% | Per-issuer |
| Investment-grade corporates | Medium | 4–8% | Rating/sector caps |
| Equities | Low | 8–15% | Low caps |
| Other (gold, etc.) | Variable | 5–15% | Strict |

Haircuts reflect liquidation risk: the collateral must be sold in the MPOR to cover the exposure; illiquid or volatile collateral needs a bigger haircut. Concentration limits prevent a counterparty from posting a single large position that can't be liquidated.

### 6.4.2 Currency and wrong-way collateral

Collateral posted in a currency different from the exposure currency introduces FX risk: if the collateral currency depreciates, its value falls. CSAs specify either a single currency (usually USD) or a currency schedule with haircuts for non-base currencies. A classic wrong-way: a counterparty posts collateral in its own currency, which devalues exactly when it defaults.

## 6.5 Rehypothecation and Segregation

### 6.5.1 Rehypothecation

**Rehypothecation** is the right of the collateral receiver to reuse posted collateral — e.g., to fund its own trades or meet its own margin calls. VM is typically rehypothecable; IM is not (post-2016 rules). Rehypothecation is economically valuable: it turns collateral into funding, reducing the funding cost of the derivatives book. It is also a source of risk: if the poster defaults, the rehypothecated collateral may be gone, and the receiver has an unsecured claim.

### 6.5.2 Segregation

**Segregation** requires collateral to be held in a bankruptcy-remote account — typically at a third-party custodian — so it is not part of the receiver's estate. Segregated collateral cannot be rehypothecated and earns only the risk-free rate (not the funding spread). This is the post-crisis treatment for IM on uncleared derivatives and for all CCP margin.

### 6.5.3 The funding trade-off

The choice between rehypothecable VM and segregated IM is a funding-vs-safety trade-off:

- **Rehypothecable VM**: cheap funding (collateral earns the CSA rate, which is typically below the bank's unsecured funding cost) but exposed to counterparty default on the rehypothecated amount.
- **Segregated IM**: safe (bankruptcy-remote) but costs the full funding spread — the MVA.

A bank that can rehypothecate VM effectively *earns* a funding benefit; a bank that must post segregated IM *pays* MVA. The net collateral funding position is a key input to FVA.

## 6.6 Netting in Detail

### 6.6.1 Close-out netting

Under the ISDA Master Agreement, all transactions under one ISDA are a single contract. On default, the **close-out amount** is the net MTM of all trades — positive and negative values offset. This is the primary exposure reducer: a portfolio of 100 swaps has exposure of the net value, not the sum of gross positive values.

### 6.6.2 Payment netting vs. close-out netting

- **Payment netting**: periodic settlement of net cash flows (e.g., daily VM) — reduces operational burden but not default exposure.
- **Close-out netting**: single net amount on default — reduces exposure.

### 6.6.3 Cross-product netting

Different asset classes (rates, FX, equity, commodity) are often under separate ISDAs with separate CSAs — no netting across them unless a **cross-product netting agreement** exists. Cross-product netting is valuable but legally complex; it requires a single master agreement covering all asset classes and is enforceable in fewer jurisdictions.

### 6.6.4 Netting sets and margining

Margining operates at the **netting set** level: each ISDA+CSA combination is a netting set, and VM/IM are computed per netting set. A bank may have dozens of netting sets with one counterparty (one per asset class or per agreement vintage), each with its own exposure and collateral.

## 6.7 The Economics of Collateral

### 6.7.1 Collateral as funding

Posted VM earns/pays the CSA rate (typically OIS or OIS−spread). For a bank that is a net *poster* of VM (e.g., a client posting to a dealer), the collateral is a funding *cost*: the bank loses the use of cash that earns only the CSA rate. For a bank that is a net *receiver*, VM is cheap funding. This asymmetry drives the FVA/MVA decomposition.

### 6.7.2 The collateral optimization problem

A bank facing multiple CSAs must decide *which* collateral to post to *which* counterparty to minimize funding cost and maximize rehypothecation benefit. The optimization considers:

- Funding cost of each collateral type (cash vs. bonds).
- Rehypothecation value (VM vs. IM).
- Concentration and eligibility limits.
- Wrong-way collateral risk.

This is the **collateral optimization** problem — a linear program solved daily by treasury. Chapter 09.10 develops the operational side.

### 6.7.3 CVA impact of collateral

Collateral reduces CVA by reducing the *effective* exposure: VM collapses current exposure to ~zero, leaving only MPOR gap risk; IM adds a buffer that further reduces the uncovered exposure. The CVA on a fully margined book is typically 1–2 orders of magnitude below the uncollateralized CVA — Chapter 09.05 quantified this.

## 6.8 Legal and Operational Risk

### 6.8.1 Enforceability

Netting and collateral enforceability depend on jurisdiction. Close-out netting is enforceable in most developed markets (US, EU, UK, Japan) but remains uncertain in some emerging markets. Banks haircut exposure for jurisdictions with questionable netting or collateral enforceability.

### 6.8.2 Title transfer vs. security interest

CSA collateral can be transferred by **title transfer** (outright sale with obligation to return equivalent collateral) or **security interest** (pledge). Title transfer is simpler but gives the receiver full ownership (and rehypothecation rights); security interest preserves ownership but complicates rehypothecation. The 1995 ISDA English Law CSA uses title transfer; the 1995 New York CSA uses security interest.

### 6.8.3 Operational risk

Collateral operations — valuation, margin calls, settlement, dispute resolution — are a major operational risk source. Failures (missed margin calls, wrong collateral, settlement fails) can leave the bank undercollateralized. Post-crisis rules mandate daily VM and robust operational processes; IMM banks must demonstrate operational competence.

## 6.9 Worked Example: CSA Economics

**Setup.** Bank has a $500$mm rates netting set with counterparty $C$, daily VM, threshold $0$, MTA $250$k, cash collateral at OIS−5bp, IM $3$mm segregated.

**VM funding:** Bank's average VM balance = $8$mm (net poster). It pays OIS−5bp on $8$mm ≈ $8{,}000 × 0.0005 = $4$/day ≈ $1$k/yr — trivial. But the *opportunity cost* is the bank's unsecured funding spread (~150bp) minus OIS−5bp (~45bp) = ~100bp on $8$mm ≈ $80$k/yr — the FVA on VM.

**IM funding:** $3$mm segregated IM earns OIS (~45bp) but costs the bank's funding (~195bp) → net cost ~150bp on $3$mm ≈ $45$k/yr — the MVA.

**CVA reduction:** uncollateralized CVA on $500$mm ~$5$mm; margined CVA ~$0.3$mm → saving ~$4.7$mm of capital charge. The collateral costs (~$125$k/yr funding) are trivial compared to the CVA/capital saving — margining is overwhelmingly beneficial *if* the counterparty posts VM.

## 6.10 Summary

- **CSA** specifies eligible collateral, thresholds, haircuts, interest rates, and rehypothecation rights.
- **VM** covers current MTM, is rehypothecable, and provides cheap funding; **IM** covers potential exposure, is segregated, and costs MVA.
- **Netting** collapses exposure to the net MTM; **close-out netting** is the primary exposure reducer.
- **Collateral optimization** balances funding cost, rehypothecation value, and eligibility.
- **Legal enforceability** varies by jurisdiction; operational risk is material.
- Collateral reduces CVA by 1–2 orders of magnitude but introduces funding costs (FVA/MVA) that must be managed.
