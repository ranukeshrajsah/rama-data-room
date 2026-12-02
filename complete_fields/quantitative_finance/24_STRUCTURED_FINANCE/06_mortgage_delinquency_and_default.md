---
title: "06. Mortgage Delinquency and Default: The Credit Side of RMBS"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/06_mortgage_delinquency_and_default.md
document_type: document
last_reviewed: 2026-11-30
---
# 06. Mortgage Delinquency and Default: The Credit Side of RMBS

## 6.1 Introduction

While prepayment determines the *timing* of MBS cash flows, default determines the *losses*. Mortgage delinquency and default are the credit risk of residential mortgage pools — the risk that borrowers stop paying and the property is foreclosed at a loss. This chapter develops the delinquency pipeline, the default drivers, the loss-given-default mechanics, and the models used to forecast mortgage credit performance. It is the credit counterpart to the prepayment chapter.

**Canonical references.. Fabozzi on mortgage credit; "The Big Short" (Lewis); FCIC report; CFPB mortgage data; CoreLogic/Black Knight delinquency data; "Subprime: The Other Side of the Coin" literature; Fannie/Freddie loan performance data.

## 6.2 The Delinquency Pipeline

### 6.2.1 Delinquency stages

Mortgage delinquency follows a staged pipeline:

- **Current**: payments on time.
- **30 days delinquent (D30)**: first missed payment.
- **60 days delinquent (D60)**: second missed payment.
- **90 days delinquent (D90)**: third missed payment — the critical threshold.
- **Foreclosure**: legal process initiated.
- **REO (real estate owned)**: property taken back by lender.
- **Liquidation**: property sold.

The transition probabilities between stages are the key credit metrics.

### 6.2.2 The D90 threshold

90-day delinquency is the industry-standard "default" proxy — a loan 90+ days delinquent is likely headed to foreclosure. Rating agencies and regulators use D90+ as the default definition for RMBS. D30/D60 are leading indicators.

### 6.2.3 Cure rates

Many delinquent loans **cure** — borrowers catch up. Cure rates are high at D30 (50–70%) and decline at D60/D90. The cure rate is a key model input: it determines how many D30s become D90s.








## 6.3 Default Drivers

### 6.3.1 Borrower characteristics

- **FICO score**: the dominant predictor — lower FICO → higher default.
- **Loan-to-value (LTV)**: higher LTV → less equity cushion → higher default.
- **Debt-to-income (DTI)**: higher DTI → more payment stress → higher default.
- **Documentation**: stated-income/no-doc loans default more.
- **Occupancy**: investor properties default more than owner-occupied.
- **Property type**: condos, manufactured homes default more.

### 6.3.2 Loan characteristics

- **Loan purpose**: purchase vs. refinance vs. cash-out — cash-out refi defaults more.
- **Term**: 30Y vs. 15Y vs. interest-only — IO and negative-amortization default more.
- **Rate type**: ARMs with resets default more at reset (payment shock).
- **Prepayment penalty**: presence reduces strategic default but also reduces refi.

### 6.3.3 Macroeconomic factors

- **Unemployment**: the dominant macro driver — job loss → income loss → default.
- **House prices**: falling prices → negative equity → strategic default (borrower owes more than property worth).
- **Interest rates**: rising rates → payment shock on ARMs, reduced refi options.
- **Regional factors**: local unemployment, house price declines.

## 6.4 The Default Model

### 6.4.1 Hazard rate approach

The standard approach models default as a hazard rate $\lambda(t)$ — the instantaneous probability of default given survival to $t$:

$$
\mathbb{P}(\text{default in } [t, t+dt] | \text{survival to } t) = \lambda(t)\,dt.
$$

The hazard rate depends on loan characteristics, macro factors, and seasoning.

### 6.4.2 The competing risks: prepayment vs. default

A borrower can either prepay (refinance/sell) or default — these are **competing risks**. The model must handle both simultaneously: a borrower who would have defaulted may prepay instead (if rates fall), and vice versa. This is why MBS models are complex — the prepayment and default models interact.

### 6.4.3 Loss given default (LGD)

LGD = 1 − recovery. For mortgages, recovery = foreclosure sale price / loan balance. LGD depends on:

- **LTV at default**: higher LTV → lower recovery → higher LGD.
- **House price decline**: falling prices → lower recovery.
- **Foreclosure costs**: legal, maintenance, selling costs (~20–30% of property value).
- **Timeline**: longer foreclosure → more costs, more price decline.

Typical mortgage LGD: 20–50% for prime, 40–70% for subprime (higher LTV, weaker markets).

## 6.5 Worked Example: Subprime Pool Loss

**Setup.** $100$mm subprime pool, 30Y, WAC 7%, average LTV 95%, FICO 620, 2006 vintage.

**Assumptions:** peak default rate ~15% (vs. ~3% for prime), average LGD ~50%, foreclosure timeline ~18 months.

**Loss calculation:**

- Cumulative defaults: ~15% of pool = $15$mm.
- Loss per default: LGD 50% × loan balance → $7.5$mm loss on $15$mm defaults.
- But recoveries come over time and house prices fall during foreclosure → realized LGD higher, ~60%.
- **Total loss**: ~$9$mm = 9% of pool.

**Tranche impact:** a deal with 20% subordination absorbs the 9% loss entirely in mezzanine/equity — senior tranche survives. A deal with 5% subordination would see the senior tranche take losses.

This is why subordination levels were critical: deals with inadequate subordination (AAA on thin enhancement) failed.

## 6.6 The 2008 Experience

### 6.6.1 What went wrong

The subprime crisis was a *correlated* default event:

- House prices fell ~30% nationally, ~50%+ in some markets.
- Unemployment rose.
- Defaults exceeded model predictions by 2–3×.
- Correlation went to ~1 — all subprime mortgages defaulted together.
- LGD was higher than modeled (foreclosure glut, fire sales).

### 6.6.2 The model failures

- **Correlation**: models assumed diversification; reality was systemic.
- **House price assumption**: models assumed stable or rising prices; prices fell.
- **Underwriting**: stated-income, no-doc, and risky products were mis-modeled.
- **Rating agency models**: underestimated tail risk (Chapter 11).

### 6.6.3 The aftermath

- Private-label RMBS issuance collapsed ~90%.
- Agency RMBS (Fannie/Freddie/Ginnie) dominated — with government guarantee.
- Underwriting standards tightened dramatically.
- The market shifted to "agency-only" — private-label hasn't recovered.

## 6.7 Modern Mortgage Credit Modeling

### 6.7.1 Agency loan performance

Post-crisis agency loans are much higher quality: FICO ~750+, LTV ~80%, full documentation. Default rates ~0.5–1% — very low. The credit risk is minimal; the risk is prepayment and interest rate.

### 6.7.2 Non-QM and jumbo

Non-QM (non-qualified mortgage) loans — no income verification, higher LTV — are a growing segment with more credit risk. Jumbo loans (>$750k) are prime but larger.

### 6.7.3 The current environment

As of 2024–2025: mortgage rates ~7%, refinancing frozen, delinquencies low (~1–2% D30) but rising slowly. House prices have held up (supply constraints). The credit risk is contained but monitored.

## 6.8 Summary

- **Delinquency pipeline**: D30 → D60 → D90 → foreclosure → REO → liquidation; D90 is the default proxy.
- **Default drivers**: FICO, LTV, DTI, documentation, occupancy, macro (unemployment, house prices).
- **LGD**: recovery = foreclosure sale / balance; depends on LTV, house prices, foreclosure costs.
- **Competing risks**: prepayment and default interact — both must be modeled.
- **2008**: correlated defaults + house price decline + inadequate subordination → crisis.
- Modern agency loans are high quality; private-label has shrunk dramatically.
