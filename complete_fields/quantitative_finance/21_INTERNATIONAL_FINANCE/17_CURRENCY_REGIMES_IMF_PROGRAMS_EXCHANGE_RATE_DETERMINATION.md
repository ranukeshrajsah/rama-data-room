---
title: "21.17 Currency Regimes, IMF Programs, and Exchange Rate Determination Deep Dive"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/17_CURRENCY_REGIMES_IMF_PROGRAMS_EXCHANGE_RATE_DETERMINATION.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.17 Currency Regimes, IMF Programs, and Exchange Rate Determination Deep Dive

## 1. Introduction

This file extends international finance into: (i) **exchange rate regimes** — the trilemma, regime classification, and transition dynamics; (ii) **IMF programs** — conditionality, conditionality failure, and moral hazard; and (iii) **exchange rate determination** — monetary vs. portfolio balance models, overshooting, and long-run determinants. Canonical references: Obstfeld & Rogoff (2001) *Foundations of International Macroeconomics*; IMF Article IV reports; Calvo & Reinhart (2002) *Fear of Floating*.

## 2. Exchange Rate Regimes

### 2.1 The trilemma (impossible trinity)

A country cannot simultaneously have:

1. **Fixed exchange rate**
2. **Free capital mobility**
3. **Independent monetary policy**

Choose two of three:

| Regime | Exchange rate | Capital mobility | Monetary policy |
|---|---|---|---|
| Hard peg | Fixed | Free | Not independent |
| Managed float | Intermediate | Restricted | Partial |
| Floating | Market-determined | Free | Independent |

### 2.2 Regime classification

IMF classification (de facto, based on behavior not declared policy):

- **Hard pegs**: currency board, dollarization, monetary union.
- **Soft pegs**: conventional peg, stabilized arrangement, crawling peg.
- **Floating**: managed float, independent float.

Calvo & Reinhart (2002) found many "floaters" actually intervene heavily — **fear of floating**.

### 2.3 Regime transitions

Transitions are costly:

- **Exit from peg**: speculative attack, reserve depletion, abrupt devaluation.
- **Entry into peg**: disinflation credibility, but loss of monetary autonomy.
- **Intermediate regimes**: unstable — tend to move toward hard peg or float.

**Worked example 2.1.** UK 1992 ERM crisis: pegged GBP to DEM at 2.95. Speculators bet on devaluation → BoE raised rates to 15% → recession → forced exit → GBP fell 15% in days. Cost of defense: ~$27B reserves lost.

## 3. IMF Programs

### 3.1 Structure

IMF lending is conditional on policy reforms:

- **Stand-By Arrangement (SBA)**: short-term balance of payments support.
- **Extended Fund Facility (EFF)**: medium-term structural adjustment.
- **Rapid Financing Instrument (RFI)**: emergency financing.

### 3.2 Conditionality types

| Conditionality | Examples | Effectiveness |
|---|---|---|
| Fiscal | Reduce deficit, raise taxes | Mixed |
| Monetary | Tighten policy, raise rates | Effective for inflation |
| Structural | Privatize, deregulate | Slow, political |
| Financial sector | Recapitalize banks | Critical for crises |

### 3.3 Program failure

IMF programs often fail due to:

- **Political economy**: reforms impose costs on powerful groups.
- **Ownership**: governments don't believe in conditionality.
- **Design**: one-size-fits-all conditionality ignores country specifics.
- **Moral hazard**: IMF bailout reduces incentive for self-insurance.

**Worked example 3.1.** Argentina 2018: $57B IMF program, largest ever. Conditionality: fiscal consolidation, monetary tightening. Program failed → Macri lost election → Fernández government renegotiated → 2020 debt restructuring ($65B haircut). Lesson: IMF programs need political sustainability.

### 3.4 Moral hazard debate

Critics argue IMF bailouts create moral hazard: countries borrow recklessly expecting bailout. Defenders argue IMF programs prevent contagion and provide breathing room for adjustment.

## 4. Exchange Rate Determination

### 4.1 Monetary model

Exchange rate determined by money supply and demand:

$$s = m - m^* - \alpha(y - y^*) + \beta(i - i^*)$$

where $s$ is log exchange rate, $m$ money supply, $y$ income, $i$ interest rate. Domestic money supply increase → depreciation.

### 4.2 Portfolio balance model

Exchange rate determined by asset market equilibrium:

$$s = f(B, B^*, i, i^*)$$

where $B$ is net foreign asset position. Current account deficits → depreciation to restore equilibrium.

### 4.3 Overshooting (Dornbusch 1976)

Monetary expansion → immediate depreciation (prices sticky) → gradual appreciation as prices adjust. Exchange rate overshoots long-run equilibrium.

**Worked example 4.1.** Fed cuts rates 2% → USD depreciates 10% immediately → over 2 years appreciates 5% as prices adjust → net depreciation 5% = long-run equilibrium. Overshooting = 5% excess depreciation.

### 4.4 Long-run determinants

- **Purchasing power parity (PPP)**: exchange rate adjusts to equalize price levels.
- **Interest rate parity (IRP)**: forward premium = interest differential.
- **Balassa-Samuelson**: productivity growth → real appreciation.
- **Terms of trade**: commodity exporters' currencies track commodity prices.

## 5. Canonical References

- Obstfeld, M., Rogoff, K. (2001). *Foundations of International Macroeconomics*, MIT Press.
- Calvo, G., Reinhart, C. (2002). *Fear of Floating*, NBER w7993.
- Dornbusch, R. (1976). *Expectations and exchange rate dynamics*, JPE.
- IMF Article IV consultations; IMF program documents.
- Reinhart, C., Rogoff, K. (2009). *This Time Is Different*, Princeton.
- Frankel, J., Rose, A. (1995). *Estimating the profit function of an exchange-rate regime classifier*, JIMF.

## 6. Exercises

1. A country has fixed exchange rate, free capital mobility, independent monetary policy. Which trilemma constraint must it abandon? Analyze implications.
2. IMF program: fiscal deficit 8% GDP, inflation 30%, reserves $10B, imports $5B/month. Design conditionality and assess success probability.
3. Monetary model: domestic money supply +10%, foreign unchanged. Predict exchange rate change if PPP holds and prices adjust in 1 year.
4. Dornbusch overshooting: interest rate cut 3%, long-run depreciation 6%. Estimate immediate depreciation and adjustment path.
