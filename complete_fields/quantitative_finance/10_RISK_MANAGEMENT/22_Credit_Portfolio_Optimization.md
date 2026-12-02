---
title: "22 — Credit Portfolio Optimization and Structured Credit"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/22_Credit_Portfolio_Optimization.md
document_type: document
last_reviewed: 2026-11-30
---
# 22 — Credit Portfolio Optimization and Structured Credit

## 22.1 Credit Portfolio Construction

Credit portfolios differ from equity portfolios in several ways:
returns are asymmetric (limited upside, large downside), defaults are
clustered (correlation spikes in crises), and recovery rates are
uncertain. Credit portfolio construction must account for these features.

### 22.1.1 Credit risk factors

- **Default risk**: the risk that the obligor defaults.
- **Spread risk**: the risk that credit spreads widen or narrow.
- **Recovery risk**: the uncertainty in recovery rates.
- **Liquidity risk**: the risk that the position cannot be exited.
- **Concentration risk**: the risk of large exposures to single names
  or sectors.

### 22.1.2 Credit portfolio optimization

Credit portfolios are typically optimized to maximize return subject
to constraints on: (i) default risk (PD, LGD, EAD), (ii) spread risk
(duration, spread duration), (iii) concentration, and (iv) liquidity.

## 22.2 Structured Credit Products

### 22.2.1 Collateralized debt obligations (CDOs)

CDOs pool loans or bonds and tranche the cash flows into senior,
mezzanine, and equity tranches. The tranching creates different risk-
return profiles: senior tranches are safer but lower yield, equity
tranches are riskier but higher yield.

### 22.2.2 Synthetic CDOs

Synthetic CDOs use credit default swaps to transfer credit risk
without transferring the underlying assets. They are cheaper and
more flexible than cash CDOs but introduce counterparty risk.

### 22.2.3 CLOs (Collateralized Loan Obligations)

CLOs are CDOs backed by leveraged loans. They are the largest segment
of structured credit, with $1T+ outstanding. CLOs are typically
bought by institutional investors seeking yield with moderate risk.

## 22.3 Credit Risk Management

### 22.3.1 Credit limits

Credit limits constrain exposure to single names, sectors, and
geographies. Limits are typically based on: (i) PD and LGD, (ii)
concentration, (iii) liquidity, and (iv) regulatory capital.

### 22.3.2 Credit hedging

Credit exposures can be hedged with: (i) CDS (credit default swaps),
(ii) index CDS (CDX, iTraxx), (iii) total return swaps, and (iv)
options on credit spreads.

### 22.3.3 Credit stress testing

Credit stress tests simulate default scenarios: (i) idiosyncratic
defaults (single-name stress), (ii) sector stress (e.g., energy
sector downturn), (iii) systemic stress (2008-style crisis), and
(iv) rating migration stress.

## 22.4 References

- Hull & White, "Valuation of a CDO and an nth to default CDS without
  Monte Carlo simulation", *Journal of Derivatives* 12(2), 2004.
- Jarrow, Lando, Turnbull, "A Markov model for the term structure of
  credit risk spreads", *Review of Financial Studies* 10(2), 1997.
- Basel Committee, "International Convergence of Capital Measurement
  and Capital Standards", 2004.
- O"Kane, *Modelling Single-name and Multi-name Credit Derivatives*,
  Wiley, 2008.
