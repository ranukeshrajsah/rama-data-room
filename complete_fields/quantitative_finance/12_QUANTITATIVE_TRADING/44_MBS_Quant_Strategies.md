---
title: "47 — Quantitative Strategies for Mortgage-Backed Securities"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/44_MBS_Quant_Strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# 47 — Quantitative Strategies for Mortgage-Backed Securities

## 47.1 MBS Overview

Mortgage-backed securities (MBS) are bonds backed by pools of
mortgages. They are the largest fixed income market segment and
provide exposure to residential and commercial real estate debt.

### 47.1.1 MBS types

- **Agency MBS**: backed by government-sponsored enterprises (Fannie
  Mae, Freddie Mac, Ginnie Mae); low default risk but prepayment risk.
- **Non-agency MBS**: backed by private lenders; higher default risk
  but higher yield.
- **CMBS**: backed by commercial mortgages; higher yield but higher
  risk.
- **RMBS**: backed by residential mortgages; the largest MBS segment.

### 47.1.2 MBS risk factors

- **Prepayment risk**: borrowers can prepay mortgages, shortening
  the bond's life; prepayment risk is the key MBS risk.
- **Extension risk**: when rates rise, prepayments slow, extending
  the bond's life; extension risk is the opposite of prepayment risk.
- **Convexity risk**: MBS have negative convexity — they underperform
  when rates move in either direction.
- **Credit risk**: non-agency MBS have default risk; agency MBS have
  minimal default risk.

## 47.2 MBS Quantitative Strategies

### 47.2.1 Prepayment modeling

Prepayment models estimate the likelihood of prepayment based on:
(i) interest rate incentives (refinancing), (ii) burnout (prior
prepayments), (iii) seasonality, and (iv) borrower behavior.

### 47.2.2 MBS relative value

Trade relative value between MBS and Treasuries; exploit mispricing
in prepayment risk, convexity, and liquidity.

### 47.2.3 MBS carry

MBS carry is the excess return of MBS over Treasuries: the spread.
High-carry MBS (high yield, high prepayment risk) earn higher returns
but with higher risk.

### 47.2.4 MBS duration management

MBS duration is negative convexity — it decreases when rates fall
(prepayments increase) and increases when rates rise (prepayments
slow). Duration management is essential for MBS portfolios.

## 47.3 MBS Risk Management

### 47.3.1 Prepayment risk management

Hedge prepayment risk with: (i) interest rate swaps, (ii) Treasury
futures, (iii) swaptions, and (iv) MBS options.

### 47.3.2 Convexity management

Hedge convexity risk with: (i) Treasury futures, (ii) swaptions,
(iii) MBS options, and (iv) duration overlays.

### 47.3.3 Liquidity management

MBS markets can be illiquid in stress; liquidity management is
essential for MBS strategies.

## 47.4 References

- Fabozzi, *Bond Markets, Analysis, and Strategies*, Pearson, 2012.
- Tuckman & Serrat, *Fixed Income Securities: Tools for Today's Markets*,
  Wiley, 2012.
- Fabozzi & Mann, *Introduction to Mortgage-Backed Securities*, Wiley,
  1999.
