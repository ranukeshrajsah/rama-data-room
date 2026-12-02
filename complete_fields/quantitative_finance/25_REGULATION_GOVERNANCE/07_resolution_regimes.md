---
title: "07. Resolution Regimes: Living Wills, Bail-In, and TLAC"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/25_REGULATION_GOVERNANCE/07_resolution_regimes.md
document_type: document
last_reviewed: 2026-11-30
---
# 07. Resolution Regimes: Living Wills, Bail-In, and TLAC

## 7.1 Introduction

Bank resolution is the framework for handling failing banks without taxpayer bailouts. Post-crisis reforms — Dodd-Frank Title II (US), the Bank Recovery and Resolution Directive (BRRD, EU), and the Financial Stability Board's Key Attributes — established resolution regimes that aim to resolve banks in an orderly way, using bank creditors' funds rather than public money. This chapter develops the resolution framework: living wills (recovery and resolution plans), bail-in, total loss-absorbing capacity (TLAC), and the cross-border challenges.

**Canonical references.. FSB *Key Attributes of Effective Resolution Regimes*; Dodd-Frank Title II; BRRD (Directive 2014/59/EU); "Resolution" by Avgouleas; EBA resolution framework; SRB (Single Resolution Board) documentation.

## 7.2 The Resolution Framework

### 7.2.1 Why resolution?

Before the crisis, failing banks were either:

- **Bailed out** by taxpayers (too big to fail).
- **Allowed to fail** disorderly (Lehman — chaos).

Resolution regimes aim for a third option: **orderly resolution using bank creditors' funds** — shareholders first, then creditors, with critical functions (payments, deposits) preserved.

### 7.2.2 The resolution authority

Each jurisdiction has a resolution authority:

- **US**: FDIC (for insured banks) and the Orderly Liquidation Authority (OLA) for systemically important firms.
- **EU**: Single Resolution Board (SRB) for eurozone banks; national resolution authorities for others.
- **UK**: Bank of England (resolution authority for banks).
- **Global**: FSB coordinates cross-border resolution.

## 7.3 Recovery and Resolution Plans ("Living Wills")

### 7.3.1 The requirement

Systemically important banks must maintain **recovery and resolution plans**:

- **Recovery plan**: what the bank will do to restore capital/liquidity if it approaches distress (e.g., asset sales, capital raising, business divestment).
- **Resolution plan**: how the resolution authority will resolve the bank if recovery fails (e.g., bail-in, bridge bank, sale).

### 7.3.2 The plan contents

- **Critical functions**: which functions must be preserved (payments, deposit-taking, clearing).
- **Capital and liquidity**: current position and recovery triggers.
- **Organizational structure**: how the bank is structured to be resolvable (e.g., separable entities).
- **Operational continuity**: how critical functions continue during resolution.
- **Funding**: how the resolved entity is funded.

### 7.3.3 The "resolvability" requirement

Banks must be **resolvable** — structured so they can be resolved without systemic disruption. This includes:

- **Separability**: critical functions can be sold or transferred.
- **Capital structure**: enough loss-absorbing capacity (TLAC/MREL).
- **Operational**: systems and data to support resolution.
- **Governance**: clear decision-making during resolution.

## 7.4 Bail-In

### 7.4.1 The mechanism

**Bail-in** is the power to write down or convert bank liabilities to equity — using creditors' funds to recapitalize the bank instead of taxpayer money.

**The bail-in waterfall:**

1. **Shareholders**: equity is written down first — they absorb losses.
2. **Subordinated debt**: Tier 2 capital is converted or written down.
3. **Senior unsecured debt**: may be bailed in if needed.
4. **Insured deposits**: protected up to the insurance limit ($250k EU, $250k US).
5. **Exempted liabilities**: secured debt, operational liabilities, certain deposits may be exempt.

### 7.4.2 The bail-in vs. bailout

Bail-in replaces bailout: instead of taxpayers injecting capital, creditors' claims are written down or converted to equity. This:

- **Protects taxpayers**: no public money needed.
- **Imposes losses on creditors**: shareholders and bondholders bear the cost.
- **Preserves critical functions**: the bank continues operating with new equity.

### 7.4.3 The bail-in controversy

Bail-in is controversial:

- **Creditor losses**: bondholders may lose everything — creating moral hazard concerns.
- **Contagion**: bail-in of one bank may trigger runs on others (creditors flee).
- **Legal uncertainty**: the rules for bail-in are complex and untested in a major crisis.
- **Cross-border**: coordinating bail-in across jurisdictions is hard.

## 7.5 Total Loss-Absorbing Capacity (TLAC)

### 7.5.1 Definition

TLAC is the minimum amount of **loss-absorbing capacity** a global systemically important bank (G-SIB) must hold — capital and liabilities that can be bailed in.

$$
\text{TLAC} = \text{Tier 1 + Tier 2 capital} + \text{eligible senior debt}.
$$

### 7.5.2 The requirement

G-SIBs must hold TLAC equal to **18% of RWA** (or 16% of leverage exposure) — phased in 2019–2022. The TLAC must be held at the **resolution entity** (the top-level entity that will be resolved).

### 7.5.3 Eligible TLAC instruments

- **Tier 1 capital**: CET1, AT1.
- **Tier 2 capital**: subordinated debt.
- **Senior unsecured debt**: with remaining maturity >1 year — the main TLAC instrument.

### 7.5.4 The MREL equivalent

In the EU, the equivalent is **Minimum Requirement for Eligible Liabilities (MREL)** — set by the SRB for each bank, calibrated to the bank's size and risk.

## 7.6 Resolution Tools

### 7.6.1 The resolution tools

Resolution authorities can use:

- **Bail-in**: write down/convert liabilities to equity.
- **Bridge bank**: transfer critical functions to a temporary bridge bank.
- **Sale**: sell the bank or parts to a buyer.
- **Asset separation**: transfer assets to a bad bank.
- **Bail-in + recapitalization**: combine tools.

### 7.6.2 The "single point of entry" vs. "multiple point of entry"

- **Single point of entry (SPE)**: resolve at the top-level holding company — bail in the parent's liabilities, keep subsidiaries operating. Preferred for global banks.
- **Multiple point of entry (MPE)**: resolve subsidiaries individually — more complex but preserves local operations.

Most G-SIBs use SPE — it simplifies cross-border resolution.

## 7.7 Cross-Border Resolution

### 7.7.1 The challenge

Global banks operate in multiple jurisdictions — each has its own resolution authority, insolvency law, and creditor hierarchy. Coordinating resolution across borders is the hardest problem.

### 7.7.2 The FSB framework

The FSB's **Key Attributes** establish principles for cross-border resolution:

- **No creditor worse off**: creditors shouldn't be worse off in resolution than in liquidation.
- **Home-host cooperation**: home and host authorities must cooperate.
- **Recognition**: jurisdictions should recognize each other's resolution actions.
- **Crisis management groups (CMGs)**: bank-specific groups of home/host authorities for coordination.

### 7.7.3 The unresolved issues

- **Legal recognition**: not all jurisdictions recognize foreign resolution actions.
- **Creditor hierarchy**: different jurisdictions have different creditor priorities.
- **Liquidity**: resolved entities need liquidity — cross-border liquidity is hard.
- **TLAC recognition**: not all jurisdictions recognize TLAC instruments issued in other jurisdictions.

## 7.8 Worked Example: A Bank Resolution

**Setup.** Bank fails — losses exceed capital. Resolution authority steps in.

**Resolution process:**

1. **Recovery fails**: bank can't restore capital — resolution triggered.
2. **Resolution plan**: SPE at the holding company.
3. **Bail-in**: shareholders wiped out; subordinated debt converted to equity; senior debt partially bailed in to recapitalize.
4. **Bridge**: critical functions transferred to a bridge entity or sold.
5. **Resolution**: bank continues operating with new equity — depositors protected, critical functions preserved.

**Outcome**: no taxpayer bailout; creditors bear losses; bank resolved in an orderly way.

## 7.9 Summary

- **Resolution regimes** (Dodd-Frank, BRRD, FSB Key Attributes) handle failing banks without taxpayer bailouts.
- **Living wills** = recovery and resolution plans; banks must be "resolvable."
- **Bail-in** = write down/convert liabilities to equity — shareholders first, then creditors.
- **TLAC/MREL** = minimum loss-absorbing capacity for G-SIBs (18% RWA).
- **Tools**: bail-in, bridge bank, sale, asset separation; SPE preferred for global banks.
- **Cross-border**: the hardest problem — legal recognition, creditor hierarchy, liquidity.
