---
title: "14 — Stress-Testing a Central Bank Balance Sheet: End-to-End Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/14_central_bank_stress_test.md
document_type: document
last_reviewed: 2026-11-30
context: "the CB's liabilities are primarily currency ($2T) and bank reserves ($6T). It has $500B in capital and $200B in retained earnings. The CB does not face insolvency risk in the traditional sense — it can always create reserves — but it faces **financial risks** that affect its ability to conduct monetary policy and maintain credibility."
mandate: "identify, measure, and manage financial risks; ensure the CB can absorb losses without compromising its mandate; communicate results to stakeholders."
---
# 14 — Stress-Testing a Central Bank Balance Sheet: End-to-End Case Study

## 14.1 Situation and Mandate

A major central bank (the "CB") holds $8T in assets on its balance sheet after a decade of quantitative easing. Assets are 60% government bonds, 25% mortgage-backed securities, 10% corporate bonds, 5% other. The CB must assess the **financial risks** to its balance sheet under adverse scenarios and determine whether it has adequate capital and risk management.

**Context:** the CB's liabilities are primarily currency ($2T) and bank reserves ($6T). It has $500B in capital and $200B in retained earnings. The CB does not face insolvency risk in the traditional sense — it can always create reserves — but it faces **financial risks** that affect its ability to conduct monetary policy and maintain credibility.

**Mandate:** identify, measure, and manage financial risks; ensure the CB can absorb losses without compromising its mandate; communicate results to stakeholders.



## 14.2 Balance Sheet Structure

### 14.2.1 Assets

| Asset class | Amount | Share | Duration | Key risks |
|---|---|---|---|---|
| Government bonds | $4.8T | 60% | ~7 years | Interest-rate, inflation |
| MBS | $2.0T | 25% | ~5 years | Prepayment, credit |
| Corporate bonds | $0.8T | 10% | ~4 years | Credit, spread |
| Other | $0.4T | 5% | ~2 years | Various |
| **Total** | **$8.0T** | **100%** | **~6 years** | |

### 14.2.2 Liabilities

| Liability | Amount | Share | Notes |
|---|---|---|---|
| Currency | $2.0T | 25% | Non-interest-bearing |
| Bank reserves | $6.0T | 75% | Interest-bearing (IORB) |
| Other liabilities | $0.2T | — | Reverse repos, etc. |
| **Total** | **$8.2T** | **100%** | |

**Equity:** $500B capital + $200B retained earnings = $700B. Note liabilities exceed assets by $200B — this is normal for a central bank (seigniorage and deferred asset accounting).

## 14.3 Risk Identification

### 14.3.1 Interest-rate risk

The CB's bond holdings lose value when rates rise. Duration ~6 years means a 100 bp rate rise reduces asset value by ~6% = $480B. This is an **accounting loss** but not an insolvency risk — the CB can hold bonds to maturity or mark losses through equity over time.

**Policy risk:** if the CB must sell bonds (QT) into a rising-rate environment, it realizes losses that reduce future remittances to the Treasury — a **fiscal cost** that can become politically contentious.

### 14.3.2 Inflation risk

Inflation erodes the real value of nominal bond holdings. If inflation runs at 4% for a decade, the real value of $8T in bonds falls substantially. This is a **slow-burn loss** that affects the CB's ability to conduct policy and its balance sheet sustainability.

### 14.3.3 Credit risk

MBS and corporate bond holdings carry credit risk. Under a stress scenario (e.g., housing crash + corporate defaults), credit losses could reach $200–400B. The CB's capital ($700B) would absorb these losses, but the buffer would shrink.

### 14.3.4 Prepayment risk

MBS prepayments accelerate when rates fall, forcing reinvestment at lower yields — reducing future income. This is the **convexity risk** that plagues MBS portfolios.

### 14.3.5 Currency risk

Foreign currency assets (~$0.3T) expose the CB to FX risk. A 20% depreciation of reserve currencies would create ~$60B in losses.

## 14.4 Stress Scenarios

### 14.4.1 Scenario A: Inflation shock

- **Assumptions:** inflation rises to 5%, long rates rise 200 bp, credit spreads widen 100 bp, equity falls 30%.
- **Asset losses:** duration loss ~$960B (200 bp × 6 yr × $8T); credit loss ~$150B; total ~$1.1T.
- **Impact:** exceeds capital + retained earnings ($700B); losses flow to deferred asset account, reducing future remittances to Treasury by ~$400B.

### 14.4.2 Scenario B: Deflationary shock

- **Assumptions:** inflation falls to 0%, rates fall 100 bp, MBS prepayments spike, credit spreads widen 300 bp.
- **Asset effects:** duration gain ~$480B; prepayment losses ~$200B (forced reinvestment at lower yields); credit losses ~$250B; total ~$-30B to $-470B depending on reinvestment assumptions.
- **Impact:** smaller accounting impact but **policy paralysis risk** — the CB may be forced to restart QE.

### 14.4.3 Scenario C: Combined shock (2008-style)

- **Assumptions:** GDP −6%, unemployment 10%, rates fall 300 bp, credit spreads widen 600 bp, housing falls 30%.
- **Asset losses:** credit losses on MBS ~$400B; corporate bonds ~$200B; duration gains ~$1.4T; total ~$-800B to $-1.0T (net gain offset by credit losses and prepayment risk).
- **Impact:** accounting gain but **opportunity cost** — the CB must choose between holding bonds (mark-to-market gains) and deploying liquidity for crisis response.

## 14.5 Mitigation Strategies

### 14.5.1 Balance sheet normalization

- **QT:** reduce balance sheet gradually; reinvest only maturing principal.
- **Pace:** $60B/month runoff (Treasuries + MBS caps).
- **Communication:** forward guidance on QT pace to avoid market disruption.

### 14.5.2 Risk management

- **Duration management:** shorten portfolio duration to reduce interest-rate sensitivity.
- **Diversification:** hold more TIPS to hedge inflation risk.
- **Hedging:** use interest-rate swaps to hedge duration risk.
- **Stress testing:** regular stress tests; update scenarios as risks evolve.

### 14.5.3 Capital policy

- **Loss absorption:** maintain capital buffer; recognize that losses reduce future remittances.
- **Remittance policy:** remit excess earnings only when balance sheet is strong; suspend remittances during stress.
- **Transparency:** publish annual financial statements; disclose risks.

## 14.6 Key Differences from Commercial Banks

| Feature | Commercial bank | Central bank |
|---|---|---|
| Solvency constraint | Hard (regulatory capital) | Soft (can create reserves) |
| Lender of last resort | No | Yes |
| Objective | Profit + safety | Price stability + financial stability |
| Balance sheet size | ~$10T total | ~$50T+ total (all CBs) |
| Loss impact | Insolvency, resolution | Reduced remittances, credibility risk |
| Deposit insurance | Yes | No |

## 14.7 The Exit Problem

The most significant risk is the **exit problem**: how to shrink an $8T balance sheet without disrupting markets. Key challenges:

1. **Reserve scarcity:** if QT drains reserves too fast, money markets stress (repo spike Sept 2019).
2. **Term premium:** removing the CB as buyer of long bonds raises term premia, tightening financial conditions.
3. **Market functioning:** sudden large sales could disrupt bond markets.
4. **Political economy:** losses reduce Treasury remittances; Congress may pressure the CB.

**Mitigation:** gradual QT, clear communication, flexible pace, ample reserves framework.

## 14.8 Governance and Reporting

- **Financial stability committee:** reviews balance sheet risks quarterly.
- **Stress test results:** published annually (like the Fed's stress tests).
- **Transparency:** financial statements published quarterly; risks disclosed.
- **Coordination:** coordinate with Treasury on remittance policy and fiscal dominance risks.

## 14.9 Lessons Learned

1. **The CB balance sheet is a policy tool, not just an asset portfolio** — every asset holding has monetary policy implications.
2. **Duration risk is the dominant risk** — a large bond portfolio creates large interest-rate sensitivity.
3. **The exit is harder than the entrance** — QE was easy; QT is a delicate balancing act.
4. **Fiscal dominance is the tail risk** — if losses force the CB to monetize debt, credibility suffers.

## 14.10 References

- Federal Reserve, balance sheet policy and QT framework (2014, 2017, 2022).
- BIS, central bank balance sheet research.
- Greenwood, R. and Vayanos, D. (2014), "Bond Supply and Excess Bond Returns."
- Krishnamurthy, A. and Vissing-Jorgensen, A. (2011), "The Effects of Quantitative Easing on Interest Rates."
- Caballero, R. J. (2012), "Central Banking: Time for an Unconventional Reset?"
