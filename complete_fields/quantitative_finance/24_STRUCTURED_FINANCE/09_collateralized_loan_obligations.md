---
title: "09. Collateralized Loan Obligations: Mechanics, OC/IC Tests, and the Manager"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/24_STRUCTURED_FINANCE/09_collateralized_loan_obligations.md
document_type: document
last_reviewed: 2026-11-30
---
# 09. Collateralized Loan Obligations: Mechanics, OC/IC Tests, and the Manager

## 9.1 Introduction

Collateralized loan obligations (CLOs) are the largest and most important securitization structure — actively managed portfolios of leveraged loans tranched into rated notes plus an equity residual. CLOs are the primary source of leveraged loan demand and a major institutional holding. This chapter develops the CLO mechanics in depth: the structure, the reinvestment period, the OC/IC coverage tests, the manager's role, and the economics of the equity tranche.

**Canonical references.. "The CLO Handbook"; S&P/Moody's CLO presale reports; "CLOs: A Primer" by Gorton & Souleles; Fabozzi on CLOs; LSTA leveraged loan data; "The CLO Market" by Amenc & Le Sourd.

## 9.2 CLO Structure

### 9.2.1 The basic structure

A CLO is a special purpose vehicle that:

1. **Issues notes** (senior, mezzanine tranches) to investors.
2. **Raises equity** from the equity investor(s) — the residual claimant.
3. **Uses proceeds to buy a portfolio of leveraged loans** — senior secured, floating-rate, below-investment-grade corporate loans.
4. **Actively manages the portfolio** — buys and sells loans to optimize credit quality, yield, and compliance.
5. **Distributes cash flows** per a waterfall to noteholders and equity.

### 9.2.2 Tranche structure

A typical CLO capital structure:

| Tranche | % of capital | Rating | Coupon | Risk |
|---|---|---|---|---|
| Senior | ~60–70% | AAA | Libor+130–170bp | Lowest |
| Mezzanine | ~10–15% | AA/A | Libor+250–400bp | Medium |
| Equity | ~15–20% | Unrated | Residual | Highest |

The equity tranche is the first-loss piece — it absorbs all losses before the rated tranches. Equity investors (typically CLO managers, hedge funds, banks) earn the residual after debt service.

### 9.2.3 The leveraged loan pool

CLOs buy **leveraged loans** — senior secured, floating-rate loans to corporates rated BB/B or below. Characteristics:

- **Senior secured**: first claim on borrower assets — high recovery (~60–80%).
- **Floating rate**: Libor/SOFR + spread — no interest rate risk for the CLO.
- **Diversified**: 200–400 loans across sectors and borrowers.
- **Covenant-heavy**: maintenance covenants protect lenders.

## 9.3 The CLO Life Cycle

### 9.3.1 Ramp-up period

The CLO issues notes and equity, then uses proceeds to buy loans over 3–6 months until the portfolio reaches target size (~$300–500mm for a typical CLO). During ramp-up, the portfolio may be partially invested in cash or short-term instruments.

### 9.3.2 Reinvestment period

For 3–5 years, the CLO is in **reinvestment**: as loans repay or are sold, the manager reinvests proceeds in new loans. The portfolio stays roughly constant size; the manager actively trades to optimize the portfolio. This is the CLO's active management phase.

During reinvestment:

- The manager can sell loans (including losers) and buy new ones.
- Must maintain portfolio quality (weighted average rating, spread, diversity).
- Must comply with OC/IC tests and concentration limits.

### 9.3.3 Amortization period

After reinvestment ends, the CLO **amortizes**: loan repayments are used to pay down notes sequentially (senior first). No new loans are bought. The deal winds down as the portfolio pays down.

### 9.3.4 The non-call period

Most CLOs have a **non-call period** (typically 2 years) during which the equity cannot be refinanced or the deal called — protecting noteholders from early refinancing that would hurt them.

## 9.4 The OC and IC Tests

### 9.4.1 Overcollateralization (OC) tests

OC tests measure whether the portfolio's principal exceeds the notes' principal by a required margin. For each rated tranche, there's an OC test:

$$
\text{OC ratio} = \frac{\text{portfolio principal balance}}{\text{tranche principal balance (senior + mezzanine)}}.
$$

If the OC ratio falls below the required level, the waterfall **turbo** — principal that would go to lower tranches is redirected to repay senior notes faster, building OC.

**Example:** senior OC test requires 1.20× coverage. If portfolio = $300$mm and senior + mezz = $240$mm → OC = 1.25 ✓. If portfolio drops to $280$mm → OC = 1.167 ✗ → turbo triggers.

### 9.4.2 Interest coverage (IC) tests

IC tests measure whether portfolio interest income covers tranche interest by a required margin:

$$
\text{IC ratio} = \frac{\text{portfolio interest income}}{\text{tranche interest + fees}}.
\]

If IC fails, principal collections are redirected to pay interest — protecting noteholders from interest shortfalls.

### 9.4.3 Why tests matter

OC/IC tests are the early-warning mechanism: they trigger turbo before losses reach the rated tranches. A CLO that fails tests frequently is a distressed CLO — the manager must improve the portfolio or the deal may default.

## 9.5 The Manager's Role

### 9.5.1 Active management

The CLO manager is the key value driver — it:

- **Selects loans**: buys loans that fit the portfolio mandate (rating, spread, sector, covenant).
- **Trades actively**: sells losers, buys winners, rotates the portfolio.
- **Manages defaults**: works out distressed loans, maximizes recovery.
- **Maintains compliance**: keeps the portfolio within OC/IC and concentration limits.
- **Times the market**: buys when spreads are wide, sells when tight.

### 9.5.2 Manager compensation

The manager earns:

- **Senior management fee**: ~0.20–0.40% of portfolio per year (paid senior to tranches).
- **Subordinated management fee**: ~0.20–0.50% (paid after senior debt service).
- **Equity upside**: the manager often owns equity and benefits from residual.

The equity alignment is important — managers with equity skin in the game manage more conservatively.

### 9.5.3 Manager quality

CLO performance varies significantly by manager — top managers consistently outperform. Manager selection is the key investment decision for CLO equity and mezzanine investors.

## 9.6 CLO Equity Economics

### 9.6.1 The equity return

CLO equity earns the residual: portfolio yield minus debt service minus fees. Typical equity returns: 12–18% IRR for good deals, with significant variance. Equity is levered — it amplifies both gains and losses.

### 9.6.2 Equity risk

Equity is first-loss: it absorbs defaults before rated tranches. Equity investors need:

- High portfolio yield (leveraged loans pay Libor+400–500bp).
- Low default rate (<2%/year for senior secured loans).
- Good manager selection.
- Diversification (200+ loans).

### 9.6.3 Equity vs. CLO tranche investing

- **Equity**: highest return, highest risk, no rating, illiquid.
- **Mezzanine**: moderate return, moderate risk, rated.
- **Senior**: lowest return, lowest risk, AAA-rated, most liquid.

Most CLO investors buy senior tranches (banks, insurers, asset managers); equity is held by specialist investors (CLO managers, hedge funds).

## 9.7 CLO Performance and Default Experience

### 9.7.1 Historical performance

CLOs have performed well: senior tranches have had very low default rates (~0.5% historically), mezzanine ~2–3%, equity volatile but positive on average. The 2008 crisis saw some CLO stress but far less than CDOs — CLOs held actual loans (not synthetic tranches) and had active management.

### 9.7.2 The 2020 COVID stress

COVID caused a brief CLO stress: loan prices fell, OC/IC tests failed for some deals, but recoveries were quick. Senior tranches remained safe; some equity tranches were impaired.

### 9.7.3 Current environment

As of 2024–2025: CLO issuance ~€40bn/year in Europe, ~$80bn/year in US. Leveraged loan defaults ~2–3% (elevated but manageable). CLO spreads have tightened — the market is competitive.

## 9.8 CLO vs. Other Securitizations

| Feature | CLO | RMBS | CMBS | CDO |
|---|---|---|---|---|
| Asset | Leveraged loans | Mortgages | Commercial mortgages | Bonds/loans/tranches |
| Management | Active | Passive | Special servicer | Passive (mostly) |
| Prepayment | Low (loans don't prepay much) | High | Low | Low |
| Default risk | Medium | High (subprime) | Medium | High (CDO-squared) |
| Rating | Varied | Varied | IG | Varied |
| Market size | Large | Medium | Medium | Small (post-2008) |

## 9.9 Summary

- **CLOs** = actively managed leveraged loan portfolios tranched into rated notes + equity.
- **Structure**: ramp-up → reinvestment (3–5Y) → amortization; OC/IC tests trigger turbo.
- **Manager** is the key value driver — selects, trades, and manages the loan portfolio.
- **Equity** = first-loss residual, 12–18% target IRR; rated tranches are progressively safer.
- **OC/IC tests** are the early-warning mechanism protecting rated tranches.
- CLOs performed well through 2008 and 2020 — the most resilient securitization structure.
