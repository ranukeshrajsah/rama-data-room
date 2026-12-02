---
title: "10. Accounting and Provisioning: IFRS 9, CECL, and the EL/UL Boundary"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/08_CREDIT_RISK/10_ifrs9_cecl_and_provisioning_frameworks.md
document_type: document
last_reviewed: 2026-11-30
---
# 10. Accounting and Provisioning: IFRS 9, CECL, and the EL/UL Boundary

## 10.1 Introduction

Credit-risk measurement serves two masters: pricing/capital (risk-neutral, derivatives-focused) and accounting provisions (physical-measure, expected-loss-focused). This chapter develops the IFRS 9 expected-credit-loss framework, the US CECL standard, the staging model and significant-increase-in-credit-risk (SICR) triggers, forward-looking adjustments, the interaction between provisions and regulatory/economic capital, and the cyclical dynamics that made provisioning a policy tool after 2008.

**Canonical references.** IFRS 9 *Financial Instruments* (2014); FASB ASC 326 (CECL, 2016); Basel Committee guidance on provisioning; Lando, *Credit Risk Modeling*, Ch. 8; BCBS *Guidance on credit risk and accounting for expected credit losses* (2015).

## 10.2 IFRS 9 Expected Credit Loss

### 10.2.1 The ECL formula

IFRS 9 requires measuring credit losses as **expected credit losses** over the life of the instrument:

$$ECL = \sum_{t} PD(t)\times LGD(t)\times EAD(t)\times D(t),$$

where $PD$, $LGD$, $EAD$ are lifetime (or 12-month, for stage 1) estimates discounted at the original effective interest rate. Key features:

- **Lifetime horizon**: unlike incurred-loss (old IAS 39) which recognized losses only when incurred, IFRS 9 provisions for *expected* losses over the instrument's life — a forward-looking measure.
- **No discounting at credit-adjusted rate**: ECL discounts at the original EIR, not the risky rate — provisions are not market prices.
- **Three-stage classification** determines the measurement horizon and disclosure.

### 10.2.2 The staging model

| Stage | Criterion | Measurement | Interest |
|---|---|---|---|
| 1 — Performing | No SICR since origination | 12-month ECL | Gross (unimpaired) |
| 2 — SICR | Significant increase in credit risk | Lifetime ECL | Gross |
| 3 — Credit-impaired | Default occurred | Lifetime ECL | Net of ECL |

**SICR assessment**: qualitative (watch lists, covenant breaches, rating downgrades) and quantitative (PD increase thresholds — common rule: lifetime PD more than doubles or increases by >0.5% absolute; spread widening >100bp). IFRS 9 provides a rebuttable presumption: 30+ days past due → stage 2; default definition → stage 3.

### 10.2.3 Forward-looking information

IFRS 9 requires incorporating "reasonable and supportable" forward-looking macroeconomic information — GDP forecasts, unemployment, sector outlooks — into PD/LGD estimates. This is typically implemented via:

- **Macro overlays**: PD multipliers conditioned on forecast scenarios (e.g., base/adverse).
- **Scenario weighting**: probability-weighted ECL across multiple scenarios (required — at least base + adverse).
- **Vintage curves**: loss rates by origination cohort adjusted for macro conditions.

The 2020 COVID experience showed the system's procyclicality: stage migrations and ECL charges exploded as forecasts deteriorated, then reversed — illustrating both the forward-looking intent and the volatility it introduces.

## 10.3 CECL (Current Expected Credit Loss)

### 10.3.1 The US standard

FASB ASC 326 (effective 2020 for public companies, 2021 for others) requires **lifetime ECL on all instruments from day one** — no staging; every loan/bond carries a lifetime expected-loss allowance. Key differences from IFRS 9:

- **No staging**: lifetime ECL for all instruments regardless of credit quality (though credit-quality disclosures remain).
- **No discounting of ECL**? Actually CECL discounts expected cash shortfalls at the original EIR, similar to IFRS 9.
- **Broader scope**: includes held-to-maturity debt securities, available-for-sale with credit deterioration, loans, leases, off-balance-sheet commitments.
- **Day-one loss**: CECL recognizes expected losses immediately at origination — originations can be loss-making on day one under CECL accounting.

### 10.3.2 CECL methodologies

Banks choose among: (i) vintage loss-rate curves, (ii) PD×LGD×EAD models (similar to IRB but physical measure), (iii) discounted cash-flow methods, (iv) qualitative adjustments. The standard requires reasonable and supportable forecasts but caps forecast periods (typically 2–3 years reasonable/supportable, then revert to historical).

## 10.4 PD/LGD/EAD for Accounting

### 10.4.1 Physical-measure PDs

Accounting PDs must be **physical (real-world)** probabilities — market-implied risk-neutral PDs are inappropriate because they embed risk premia (investors' required compensation), not expected default frequencies. Sources: historical default studies (Moody's/S&P), internal rating systems, statistical models. IFRS 9 explicitly requires "reasonable and supportable" estimates, not necessarily point-in-time market measures — but forward-looking adjustments are mandatory.

### 10.4.2 LGD for accounting

Accounting LGD is typically higher than market-implied (no recovery-risk premium) but lower than workout-ultimate in some cases (collateral valuations). IFRS 9 requires collateral-adjusted LGDs; CECL allows collateral to reduce ECL if foreclosure is probable.

### 10.4.3 EAD for accounting

For loans: drawn balance + expected drawdowns on commitments (CCFs). For derivatives: current exposure + expected future exposure — accounting EAD for derivatives approximates the CCR exposure profiles of Chapter 09 (EE-based). For securities: amortized cost or fair value depending on classification.

## 10.5 Procyclicality and Policy Debates

### 10.5.1 The procyclicality problem

Expected-loss provisioning is inherently procyclical: in recessions, PDs/LGDs rise → provisions surge → capital falls → lending contracts → deeper recession. Basel II's IRB had the same issue (risk weights rise in downturns); Basel III added downturn adjustments and output floors. IFRS 9's forward-looking requirement amplified the cycle in 2020: banks built reserves *before* defaults materialized (good) but then released them (also procyclical).

Policy responses: (i) through-the-cycle PDs (smooth the cycle but less responsive); (ii) macro-prudential overlays (countercyclical capital buffers); (iii) dynamic provisioning (Spain's pre-2008 system smoothed provisions); (iv) stress-testing requirements that force reserves for severe scenarios.

### 10.5.2 IFRS 9 vs. CECL comparison

| Feature | IFRS 9 | CECL |
|---|---|---|
| Horizon | 12M (stage 1) / lifetime (2–3) | Lifetime always |
| Staging | Yes | No |
| SICR trigger | Yes | Implicit |
| Day-one loss | Possible (stage 2/3 at origination) | Common |
| Forward-looking | Required | Required |
| Jurisdiction | IFRS adopters (~140 countries) | US GAAP |

Both moved from incurred-loss to expected-loss — the 2008 crisis demonstrated that incurred-loss provisioning arrived too late (losses recognized only after defaults).

## 10.6 Interaction with Capital and Pricing

### 10.6.1 Three measures of the same risk

For a given exposure, three loss measures coexist:

- **Accounting ECL** (physical PD, lifetime, EIR-discounted): provisions on balance sheet.
- **Regulatory capital** (downturn-adjusted IRB or standardized): minimum capital.
- **Pricing CVA** (risk-neutral PD, CVA formula): derivative valuation.

They differ in measure (physical vs. risk-neutral), horizon (lifetime vs. 1Y), and purpose (provision vs. capital vs. price). Reconciliation is a disclosure/management challenge; differences are economically meaningful (risk premium, horizon, conservatism).

### 10.6.2 CECL and capital interaction

Under US rules, CECL allowances can count toward regulatory capital (via retained earnings), reducing the need for separate provisions — but the allowance is accounting, capital is regulatory; they don't net mechanically. IFRS 9 provisions similarly flow through P&L to capital.

## 10.7 Worked Examples

**Example 1 (IFRS 9 staging).** $\$10$mm 5Y loan, origination PD(5Y)=2%, LGD=45%. Stage 1: 12M ECL $= PD(1Y)\times LGD\times EAD \approx 0.004\times0.45\times10{,}000{,}000 = \$18{,}000$. If PD doubles (SICR): stage 2, lifetime ECL $= 0.02\times0.45\times10{,}000{,}000 = \$90{,}000$ — a $\$72{,}000$ P&L hit from staging alone.

**Example 2 (CECL day-one).** New $\$100$mm loan, lifetime PD 3%, LGD 50%, EIR 6%: CECL allowance $\approx \int_0^5 PD(t)LGD\,D_{EIR}(t)dt \approx 0.03\times0.5\times100{,}000{,}000\times0.85 \approx \$1.3$mm recognized immediately — reducing day-one equity.

## 10.8 Summary

IFRS 9 and CECL replaced incurred-loss provisioning with expected-loss measures: IFRS 9 uses a three-stage model (12-month vs. lifetime ECL based on SICR), CECL uses lifetime ECL throughout. Both require physical-measure PDs, forward-looking macro adjustments, and scenario weighting. The EL/UL/regulatory-capital trichotomy from Chapter 08.01 maps to accounting (EL), capital (UL-based), and pricing (risk-neutral EL); their differences are economically meaningful and operationally challenging. The procyclicality of expected-loss provisioning remains an active policy concern, addressed through downturn adjustments, buffers, and stress testing. This completes the credit-risk division; Division 09 applies these credit concepts to counterparty risk and XVA.
