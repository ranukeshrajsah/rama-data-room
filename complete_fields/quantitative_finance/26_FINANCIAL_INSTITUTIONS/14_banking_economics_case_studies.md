---
title: "14. Banking Economics and Institutional Case Studies: NIM, Bank Failures, and the Business of Banking"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/26_FINANCIAL_INSTITUTIONS/14_banking_economics_case_studies.md
document_type: document
last_reviewed: 2026-11-30
---
# 14. Banking Economics and Institutional Case Studies: NIM, Bank Failures, and the Business of Banking

## 14.1 Introduction

This chapter examines the economics of banking as a business — how banks make money, why they fail, and the case studies that illustrate the dynamics. It covers net interest margin (NIM) mechanics, the economics of bank failure, and case studies of major banking crises (SVB, LTCM, Barings, Northern Rock) — the practical complement to the institutional chapters 02–13.

**Canonical references.. "The Bankers' New Clothes" (Admati & Hellwig); "Lombard Street" (Bagehot); "Too Big to Fail" by Johnson; "When Genius Failed" (LTCM); "Rogue Trader" (Barings); FDIC history; "The Anatomy of a Bank Run" literature.

## 14.1 The Economics of Banking: Net Interest Margin

### 14.1.1 The NIM formula

Net interest margin = (interest income − interest expense) / average earning assets.

For a bank with $100bn earning assets:

- **Interest income**: loans at 6% → $6bn.
- **Interest expense**: deposits at 1% → $1bn (on $100bn deposits... adjusted for reserve requirements).
- **NIM**: ($6bn − $1bn) / $100bn = 5%? — more precisely, NIM = spread × earning assets / total assets.

Typical bank NIM: 2–4%. After 2008, NIM compressed to ~2% due to low rates; post-2022 rate hikes, NIM recovered to ~3%.

### 14.1.2 The NIM drivers

- **Yield curve**: steep curve → banks borrow short, lend long → higher NIM.
- **Competition**: more competition → lower spreads → lower NIM.
- **Credit quality**: higher credit risk → higher loan rates → higher NIM (but more defaults).
- **Efficiency**: lower costs → higher profitability.
- **Regulation**: capital requirements reduce leverage → lower ROE.

### 14.1.3 The banking business model economics

A bank's profitability:

- **NIM**: ~60% of revenue.
- **Fees**: ~20% (account fees, card interchange, advisory).
- **Trading income**: ~10% (for banks with trading operations).
- **Other**: ~10%.

Costs: funding costs (~50% of revenue), operating costs (~30%), provisions (~10%), taxes (~10%).

## 14.2 The Economics of Bank Failure

### 14.2.1 Why banks fail

Banks fail when:

- **Insolvency**: losses exceed capital — assets < liabilities.
- **Illiquidity**: can't meet deposit withdrawals — assets are illiquid.
- **Runs**: depositors withdraw en masse — self-fulfilling.
- **Fraud**: insider fraud or external scams.
- **Concentration**: too much exposure to one borrower/sector.

### 14.2.2 The failure process

1. **Stress**: losses mount — capital erodes.
2. **Run**: depositors lose confidence — withdrawals accelerate.
3. **Resolution**: regulator takes over — FDIC receivership, resolution authority.
4. **Payout**: insured depositors made whole; uninsured bear losses.
5. **Resolution**: assets sold, liabilities settled, bank wound down or sold.

### 14.2.3 The cost of failure

Bank failures are costly:

- **Deposit insurance fund**: pays insured depositors.
- **Uninsured depositors**: bear losses — may lose everything.
- **Creditors**: bondholders may lose — bail-in.
- **Employees**: lose jobs.
- **Economy**: credit crunch — reduced lending.
- **Taxpayers**: implicit guarantee — may bear ultimate cost.

## 14.3 Case Study: Silicon Valley Bank (2023)

### 14.3.1 The business model

SVB was a niche bank serving tech startups and venture capital — a concentrated, specialized business model.

### 14.3.2 The failure dynamics

- **Interest rate risk**: SVB held $91bn in long-duration Treasuries/MBS — rates rose, bond values fell, unrealized losses ~$15bn.
- **Deposit concentration**: >90% uninsured deposits — tech/VC clients who could move money instantly.
- **Speed**: $40bn withdrawn in one day — digital banking enabled instant runs.
- **Supervision**: Fed supervisors failed to act on warnings — SVB was exempt from some rules (community bank exemption).

### 14.3.3 The resolution

- **FDIC receivership**: over a weekend — orderly but fast.
- **Depositor protection**: insured deposits protected; uninsured initially at risk.
- **Systemic risk exception**: Treasury/Fed protected uninsured depositors — preventing contagion.
- **No taxpayer loss**: FDIC fund covered insured; systemic risk exception covered uninsured.

### 14.3.4 The lessons

- **Interest rate risk is back**: banks must manage duration — SVB ignored it.
- **Deposit concentration**: concentrated deposits are risky — SVB's tech concentration was fatal.
- **Uninsured deposits**: uninsured deposits are flighty — SVB's >90% was a vulnerability.
- **Supervision**: regulators failed — SVB was exempt from liquidity rules.
- **Speed**: digital runs are instant — resolution must be fast.

## 14.4 Case Study: Long-Term Capital Management (1998)

### 14.4.1 The fund

LTCM was a hedge fund founded by Nobel laureates (Merton, Scholes) — used sophisticated arbitrage strategies with extreme leverage.

### 14.4.2 The strategies

- **Convergence trades**: betting on convergence of related securities.
- **Volatility trades**: betting on volatility patterns.
- **Yield curve trades**: betting on yield curve movements.

### 14.4.3 The collapse

- **Russia default (1998)**: Russia defaulted — LTCM's models didn't anticipate.
- **Leverage**: 25:1 leverage — small losses wiped out capital.
- **Liquidity**: strategies became illiquid — couldn't exit.
- **Contagion**: LTCM's failure threatened the financial system — counterparties faced huge losses.

### 14.4.4 The bailout

The Fed orchestrated a $3.6bn bailout by major banks — preventing systemic collapse. LTCM was wound down.

### 14.4.5 The lessons

- **Models can fail**: sophisticated models don't capture tail risk.
- **Leverage is dangerous**: 25:1 leverage meant small losses were catastrophic.
- **Liquidity matters**: strategies that work in normal times can fail in stress.
- **Too big to fail**: LTCM was too interconnected to fail — required bailout.
- **Nobel laureates aren't infallible**: model risk is real.

## 14.5 Case Study: Barings Bank (1995)

### 14.5.1 The collapse

Barings Bank — the UK's oldest merchant bank (founded 1762) — collapsed in 1995 due to a rogue trader.

### 14.5.2 The trader

Nick Leeson — a derivatives trader in Singapore — hid losses in an error account and made unauthorized bets on Japanese equities.

### 14.5.3 The failure

- **Unauthorized trading**: Leeson made huge bets on Nikkei futures — hiding losses.
- **Control failures**: Leeson controlled both trading and settlement — no segregation of duties.
- **Leverage**: massive positions — losses exceeded capital.
- **Collapse**: Barings lost £827mm — more than its capital — and was sold for £1.

### 14.5.4 The lessons

- **Segregation of duties**: traders shouldn't control settlement — critical control.
- **Operational risk**: operational failures can be as dangerous as market risk.
- **Rogue traders**: individual traders can destroy banks — controls must be robust.
- **Age doesn't protect**: 233-year-old bank destroyed in months.

## 14.6 Case Study: Northern Rock (2007)

### 14.6.1 The collapse

Northern Rock — a UK mortgage lender — suffered the first UK bank run in 140 years in September 2007.

### 14.6.2 The causes

- **Funding model**: relied on wholesale funding (not deposits) — fragile.
- **Securitization**: securitized mortgages — depended on securitization market.
- **Liquidity**: when securitization froze, couldn't fund — liquidity crisis.
- **Deposit run**: depositors queued outside branches — first UK run since 1866.

### 14.6.3 The resolution

- **BoE emergency lending**: provided emergency liquidity.
- **Nationalization**: government nationalized Northern Rock in 2008.
- **Deposit protection**: all deposits guaranteed.

### 14.6.4 The lessons

- **Funding matters**: reliance on wholesale funding is fragile.
- **Securitization dependency**: depending on securitization for funding is risky.
- **Liquidity is king**: illiquid assets + fragile funding = crisis.
- **Deposit insurance works**: guaranteed deposits prevented a worse run.

## 14.7 The Banking Business Model: Comparative Economics

### 14.7.1 Retail vs. investment banking economics

| Metric | Retail bank | Investment bank |
|---|---|---|
| Revenue | NIM + fees | Trading + fees |
| Costs | Funding + operating | Compensation + operating |
| Margin | ~20–30% | ~20–30% |
| ROE | ~10–15% | ~15–20% |
| Risk | Credit, liquidity | Market, counterparty |
| Capital | High (deposits) | Lower (trading) |

### 14.7.2 The universal bank economics

Universal banks combine both — diversified revenue but higher complexity and capital requirements. Post-crisis ring-fencing has increased costs.

### 14.7.3 The fintech economics

Fintechs have lower costs (no branches) but struggle with monetization — most are loss-making. The economics are unproven at scale.

## 14.8 Worked Example: A Bank's Profitability Analysis

**Setup**: Bank with $100bn assets, $90bn deposits, $10bn equity.

**Income statement:**

- Interest income: $6bn (loans at 6%).
- Interest expense: $2bn (deposits at 2.2%).
- NII: $4bn.
- Fees: $1bn.
- Trading income: $0.5bn.
- Total revenue: $5.5bn.

**Expenses:**

- Operating costs: $2bn.
- Provisions: $0.5bn.
- Taxes: $0.5bn.
- Total expenses: $3bn.

**Profit**: $2.5bn. ROE = $2.5bn / $10bn = 25%? — too high; adjust: with $10bn equity and $90bn deposits, leverage is 10:1 — ROE ~25% is high but possible for a well-run bank. More realistic: $1.5bn profit → 15% ROE.

## 14.9 Summary

- **NIM** = (interest income − interest expense) / earning assets; ~2–4%; key profitability driver.
- **Bank failure** = insolvency, illiquidity, runs, fraud, concentration; costly for depositors, creditors, economy.
- **SVB (2023)**: interest rate risk + deposit concentration + uninsured deposits → fastest run ever.
- **LTCM (1998)**: model failure + leverage + illiquidity → Fed-orchestrated bailout.
- **Barings (1995)**: rogue trader + control failures → 233-year-old bank destroyed.
- **Northern Rock (2007)**: funding model + securitization dependency → first UK run in 140 years.
- Banking economics: NIM-driven, leveraged, regulated; failure is costly but the safety net prevents systemic collapse.
