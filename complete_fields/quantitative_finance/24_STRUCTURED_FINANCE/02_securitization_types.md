---
title: "02. Securitization Types: RMBS, CMBS, ABS, CLOs, and CDOs"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/02_securitization_types.md
document_type: document
last_reviewed: 2026-11-30
---
# 02. Securitization Types: RMBS, CMBS, ABS, CLOs, and CDOs

## 2.1 Introduction

Securitization transforms illiquid pools of assets — mortgages, loans, receivables, leases — into tradable securities by selling claims on the pool's cash flows to investors. The result is a structured product whose risk is sliced into tranches with different seniority and return. This chapter surveys the major securitization types, their asset pools, structural features, and market roles. Subsequent chapters develop the waterfall mechanics, tranche pricing, correlation modeling, and prepayment/default modeling in depth.

**Canonical references.. Fabozzi, *The Handbook of Fixed Income Securities*; Fabozzi & Mann, *Structured Finance*; Gorton (2008) on securitization and the crisis; Coval, Jurek & Stafford (2009) on securitization theory; IOSCO/BCBS securitization framework; "The Story of the CDO Market" (FCIC report).

## 2.2 Residential Mortgage-Backed Securities (RMBS)

### 2.2.1 Structure

RMBS are backed by pools of residential mortgages — typically 30-year fixed-rate, but also ARMs, jumbo loans, and non-conforming loans. The pool is sold to a trust that issues pass-through certificates: investors receive a pro-rata share of the mortgage payments (principal + interest) each month. Prepayments and defaults pass through to investors, making RMBS a prepayment- and credit-sensitive asset.

### 2.2.2 Agency vs. private-label

- **Agency RMBS**: backed by mortgages guaranteed by GSEs (Fannie Mae, Freddie Mac) or Ginnie Mae. Credit risk is minimal (government guarantee); the risk is prepayment and interest rate. TBA (to-be-announced) market provides liquidity.
- **Private-label RMBS**: backed by non-conforming loans (jumbo, subprime, Alt-A) without government guarantee. Full credit risk; tranched into senior/mezzanine/junior pieces. This is where the 2008 crisis concentrated.

### 2.2.3 Cash-flow mechanics

Each month: borrowers pay P&I → servicer collects → payments allocated per the waterfall (senior interest, senior principal, mezzanine, junior, residual). Prepayments (borrowers refinancing or selling) return principal early — the key modeling challenge (Chapter 09... in this division, Chapter 04).

## 2.3 Commercial Mortgage-Backed Securities (CMBS)

### 2.3.1 Structure

CMBS are backed by pools of commercial mortgages — loans on office, retail, industrial, multifamily, hotel properties. Unlike residential, commercial loans are typically **non-recourse** (lender's only claim is the property), have balloon maturities (interest-only with principal due at maturity), and are underwritten on property cash flow (DSCR, LTV) rather than borrower credit.

### 2.3.2 Key features

- **Balloon structure**: loans pay interest monthly, principal at maturity (3–10Y). Refinancing risk is the dominant risk — the loan must be refinanced or the property sold at maturity.
- **DSCR/LTV covenants**: loan sized to property cash flow; covenant breaches trigger default.
- **Servicer advances**: servicer advances delinquent payments to keep the deal current (Chapter 13).
- **Defeasance**: borrower can replace the loan with government bonds to release the property — a prepayment-like event.

### 2.3.3 CMBS vs. RMBS

CMBS are less prepayment-sensitive (commercial borrowers don't prepay for rate declines in the same way) but more exposed to property-specific risk and refinancing risk. CMBS tranches are typically rated; the senior tranche is investment-grade.

## 2.4 Asset-Backed Securities (ABS)

### 2.4.1 Auto loans and leases

Auto ABS are backed by pools of auto loans or leases. Characteristics: shorter maturities (3–5Y), higher yields, prepayment-sensitive (borrowers can pay off early), and historically low default rates (repossessed cars recover value). The 1990s saw explosive auto ABS growth.

### 2.4.2 Credit card receivables

Credit card ABS are backed by revolving credit card balances. Features: no fixed maturity (revolving), high yields, and the **turbo structure** — early payments are trapped to build credit enhancement faster, then released to the residual. The master trust structure allows multiple series from one pool.

### 2.4.3 Student loans

Student loan ABS are backed by government-guaranteed (FFELP) or private student loans. Features: long maturities (10–20Y), government guarantee on FFELP, income-driven repayment options creating prepayment uncertainty.

### 2.4.4 Other ABS

Equipment leases, trade receivables, timeshare loans, aircraft loans/leases — each with asset-specific prepayment and default characteristics.

## 2.5 Collateralized Loan Obligations (CLOs)

### 2.5.1 Structure

CLOs are backed by pools of **leveraged loans** — senior secured, floating-rate loans to below-investment-grade corporates. The CLO issues tranches (senior, mezzanine, equity) and actively manages the loan portfolio: the manager buys and sells loans to optimize the portfolio and maintain OC/IC tests (Chapter 09).

### 2.5.2 Cash vs. synthetic

- **Cash CLO**: the manager buys actual loans; investors' money funds the purchases.
- **Synthetic CLO**: the manager uses CDS to gain exposure to the loan pool without buying the loans — used for balance-sheet relief and when loans are scarce.

### 2.5.3 CLO market

CLOs are the largest securitization market (~$1tn+). They are the primary source of leveraged loan demand and a major investor holding. CLO tranches are rated; the equity tranche is the residual claim.

## 2.6 Collateralized Debt Obligations (CDOs)

### 2.6.1 Cash flow CDOs

CDOs are backed by pools of assets — historically CDO-squared (CDOs of CDO tranches), CDOs of ABS/MBS tranches, and CDOs of corporate bonds/loans. The 2003–2007 CDO boom was dominated by **CDO-squared** and **synthetic CDOs of subprime RMBS tranches** — the instruments at the center of the crisis.

### 2.6.2 Synthetic CDOs

Synthetic CDOs use CDS to transfer credit risk without selling the underlying assets. A bank with a loan portfolio buys protection via a synthetic CDO structure, transferring the risk to investors. Synthetic CDOs of subprime tranches were a key crisis vector — they concentrated correlation risk.

### 2.6.3 CDO tranching

CDOs slice the pool's losses into tranches: equity (first loss), mezzanine, senior. The senior tranche is rated AAA if the subordination is sufficient. The crisis showed that correlation assumptions (Gaussian copula) could be badly wrong — Chapter 04 develops the correlation model and its failure.

## 2.7 Other Structured Products

### 2.7.1 Whole business securitization

Backed by the cash flows of an entire business (e.g., a franchise, a pub chain). The business's operating cash flows service the notes; the equity tranche captures residual. Common in UK/European markets.

### 2.7.2 Timeshare and receivables

Smaller markets with bespoke structures.

### 2.7.3 Insurance-linked securities (ILS)

Catastrophe bonds and collateralized reinsurance — technically securitization of insurance risk. Covered in the insurance chapter of Division 26.

## 2.8 Comparative Summary

| Type | Asset pool | Prepayment risk | Credit risk | Rating | Market size |
|---|---|---|---|---|---|
| Agency RMBS | Govt-guaranteed mortgages | High | Low | AAA | Large |
| Private-label RMBS | Non-conforming mortgages | High | High | Varied | Shrunk post-2008 |
| CMBS | Commercial mortgages | Low | Medium | IG | Medium |
| ABS | Auto, cards, student | Medium | Low-Medium | IG | Medium |
| CLO | Leveraged loans | Low | Medium | Varied | Large |
| CDO | Bonds, loans, tranches | Low | High | Varied | Shrunk |

## 2.9 The Securitization Chain

A typical securitization involves:

1. **Origination**: loans/mortgages are made by originators.
2. **Warehouse**: loans accumulate in a warehouse facility until the pool reaches critical mass.
3. **Securitization**: the pool is sold to a trust/SPV; tranches are issued.
4. **Servicing**: a servicer collects payments and distributes per the waterfall.
5. **Management** (CLOs/CMBS): active management of the pool.

Each step has its own risks and incentives — the originate-to-distribute model that drove the crisis is developed in Chapter 12 (reforms) and Chapter 13 (servicer advances).
