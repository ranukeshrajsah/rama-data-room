---
title: "11. Rating Agency Models: Moody's, S&P, and Fitch for Structured Finance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/11_rating_agency_models.md
document_type: document
last_reviewed: 2026-11-30
---
# 11. Rating Agency Models: Moody's, S&P, and Fitch for Structured Finance

## 11.1 Introduction

Credit rating agencies — Moody's, S&P, and Fitch — are the gatekeepers of structured finance. Their models determine the ratings that make tranches investable for regulated institutions, and their ratings were central to the 2008 crisis: AAA-rated subprime tranches lost 50–90%. This chapter develops the rating methodology for securitized products, the models each agency uses, the structured finance rating scale, and the post-crisis reforms (Dodd-Frank, CRA regulation).

**Canonical references.. "The Monster That Ate Wall Street"; FCIC report; "Confidence Game" (Carrington & Jacobson); Basel III CRA framework; SEC/IOSCO CRA regulation; each agency's structured finance criteria (Moody's, S&P, Fitch).

## 11.2 The Rating Agencies and Their Role

### 11.2.1 The big three

- **Moody's Investors Service**: oldest, largest structured finance rating share. Ratings: Aaa, Aa, A, Baa, Ba, B, Caa, Ca, C.
- **S&P**: similar scale — AAA, AA, A, BBB, BB, B, CCC, CC, C, D.
- **Fitch**: similar scale — AAA to D.

All three are nationally recognized statistical rating organizations (NRSROs) under US law — their ratings are used for regulatory capital purposes.

### 11.2.2 The issuer-pays model

Rating agencies are paid by the *issuer* of the securities — not the investor. This creates a conflict of interest: agencies compete for business by giving favorable ratings. The "issuer-pays" model was a major contributor to the crisis — agencies had incentives to be lenient.

### 11.2.3 The structured finance ratings

Structured finance ratings differ from corporate ratings:

- **Corporate ratings**: based on the issuer's creditworthiness over the long term.
- **Structured ratings**: based on the *expected loss* of a specific tranche — the probability and severity of loss over the tranche's life.

A structured AAA means "expected loss equivalent to a AAA corporate" — not "no risk." The AAA CDO tranche had expected loss ~0.01%/year but suffered 50%+ losses in the crisis — the model was wrong, not the rating definition.

## 11.3 The Rating Methodology for Securitized Products

### 11.3.1 The general approach

Rating agencies model the *cash flow waterfall* of the deal: they simulate loan defaults, prepayments, recoveries, and the waterfall allocation to determine the expected loss for each tranche. The process:

1. **Pool analysis**: analyze the underlying loans — characteristics, historical performance, defaults.
2. **Cash flow model**: build a model of the pool's cash flows under various scenarios.
3. **Tranche analysis**: determine which tranche absorbs losses first, how much protection each has.
4. **Expected loss**: compute the expected loss for each tranche.
5. **Rating assignment**: map expected loss to a rating.

### 11.3.2 The expected loss framework

Ratings are based on **expected loss (EL)** = probability of default × loss given default, over the tranche's life. The mapping:

- **AAA**: EL ~0.001–0.01%/year (essentially no expected loss).
- **AA**: EL ~0.01–0.05%.
- **A**: EL ~0.05–0.2%.
- **BBB**: EL ~0.2–1%.
- **BB and below**: higher EL.

For structured tranches, the EL is computed by Monte Carlo simulation of the deal — thousands of scenarios of defaults, prepayments, and recoveries.

### 11.3.3 The correlation assumption

For CDOs and tranches, the correlation assumption is critical — agencies use the Gaussian copula (Chapter 04) or similar models to simulate joint defaults. The correlation assumption was the key failure point in 2008.

## 11.4 Moody's Structured Finance Methodology

### 11.4.1 CDOROM and the copula

Moody's uses **CDOROM** (CDO Rating Model) — a Monte Carlo model based on a one-factor Gaussian copula. CDOROM simulates correlated defaults across the pool and computes tranche losses. The model takes pool characteristics, correlation assumptions, and tranche structure as inputs.

### 11.4.2 The WARF approach

For CDOs, Moody's uses the **Weighted Average Rating Factor (WARF)** — a measure of the pool's average credit quality. The WARF determines the required subordination for each rating: a pool with WARF 2000 (average BB) needs more subordination for AAA than a pool with WARF 1000 (average BBB).

### 11.4.3 Moody's RMBS models

For RMBS, Moody's uses **Moody's Default and Loss Model** — models default, prepayment, and recovery for each loan, then simulates pool performance. The model accounts for loan characteristics (FICO, LTV, documentation), macro factors (unemployment, house prices), and correlation.

## 11.5 S&P Structured Finance Methodology

### 11.5.1 The CDO Evaluator

S&P uses **CDO Evaluator** — a Monte Carlo model similar to Moody's CDOROM but with S&P's own correlation and calibration. S&P also uses **S&P CDO Monitor** for surveillance.

### 11.5.2 The RMBS model

S&P's RMBS model is **S&P Global's RMBS model** — models loan-level default, prepayment, and recovery, then aggregates to pool and tranche level.

### 11.5.3 The correlation debate

S&P was particularly criticized for its CDO ratings — the "ratings shopping" and the aggressive assumptions in CDO Evaluator. S&P paid $1.4bn to settle DOJ charges over CDO ratings.

## 11.6 Fitch Methodology

Fitch uses similar Monte Carlo approaches — **Fitch CDO model** and **Fitch RMBS model**. Fitch is smaller in structured finance but known for conservative ratings in some segments.

## 11.7 The Structured Finance Rating Scale

### 11.7.1 Investment grade vs. speculative

- **Investment grade**: AAA to BBB- — eligible for most regulated investors.
- **Speculative grade**: BB+ and below — higher risk, restricted investors.

### 11.7.2 The structured finance modifiers

Structured ratings can have modifiers:

- **Outlook**: positive/negative/stable — direction of rating change.
- **Watch**: rating under review.
- **Structured finance indicators**: e.g., "AAA (sf)" — the "sf" denotes structured finance.

## 11.8 The Crisis and the Reforms

### 11.8.1 What went wrong

The rating agencies failed because:

- **Correlation assumptions**: too low for subprime — assumed diversification, got systemic correlation.
- **Underwriting data**: agencies relied on originator data that was incomplete or misleading.
- **Issuer-pays conflict**: agencies competed for business by being lenient.
- **Model opacity**: the models were complex and not fully understood by investors.
- **AAA on CDO-squared**: correlation of correlations was not modeled.

### 11.8.2 The post-crisis reforms

- **Dodd-Frank (2010)**: created the Office of Credit Ratings (OCR) at SEC; required agencies to disclose models and methodologies; created the Financial Stability Oversight Council (FSOC) to designate SIFIs.
- **CRA regulation**: agencies must register with SEC, have compliance officers, and face liability for negligent ratings.
- **Basel III CRA framework**: banks can only use NRSRO ratings for regulatory capital; the framework was reformed to reduce reliance on ratings.
- **IOSCO code**: international standards for CRA conduct.

### 11.8.3 The current environment

Rating agencies have de-risked structured finance: fewer CDOs, more conservative assumptions, more disclosure. But the issuer-pays model remains — the conflict of interest persists.

## 11.9 The Role of Ratings Today

### 11.9.1 Regulated investors

Banks, insurers, and pension funds are required by regulation to hold investment-grade assets — ratings determine eligibility. This makes ratings a regulatory input, not just an opinion.

### 11.9.2 The "ratings shopping" problem

Issuers can choose which agency to rate their deal — creating an incentive for agencies to compete on leniency. Post-crisis reforms require disclosure of all ratings and the methodology.

### 11.9.3 Investor reliance

Many investors rely heavily on ratings — especially for complex structured products. The crisis showed this reliance is dangerous; post-crisis investors do more independent analysis.

## 11.10 Summary

- **Rating agencies** (Moody's, S&P, Fitch) rate structured tranches based on expected loss over the tranche's life.
- **Methodology**: pool analysis → cash flow model → tranche analysis → expected loss → rating.
- **Moody's CDOROM**, **S&P CDO Evaluator**, **Fitch CDO model** — Monte Carlo copula models.
- **Crisis failure**: correlation assumptions too low; issuer-pays conflict; model opacity.
- **Reforms**: Dodd-Frank OCR, CRA registration, IOSCO code, Basel III CRA framework.
- Ratings remain a regulatory input — the issuer-pays model and the reliance on ratings persist.
