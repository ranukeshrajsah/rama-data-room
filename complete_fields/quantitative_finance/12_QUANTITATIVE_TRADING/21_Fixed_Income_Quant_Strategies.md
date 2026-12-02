---
title: "21 — Fixed Income Quantitative Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/21_Fixed_Income_Quant_Strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# 21 — Fixed Income Quantitative Strategies

## 21.1 The Fixed Income Landscape

Fixed income markets are the largest asset class ($130T+ globally)
and offer diverse opportunities for quantitative strategies. Fixed
income returns come from: (i) carry (coupon income), (ii) rolldown
(price convergence as bonds approach maturity), and (iii) capital
gains (price appreciation).

### 21.1.1 Fixed income risk factors

- **Duration**: sensitivity to interest rate changes.
- **Spread duration**: sensitivity to credit spread changes.
- **Convexity**: second-order sensitivity to rate changes.
- **Curve risk**: sensitivity to yield curve shape changes.
- **Inflation risk**: sensitivity to inflation changes.

### 21.1.2 Fixed income strategies

- **Yield curve trades**: steepeners, flatteners, butterflies on
  government bond curves.
- **Credit trades**: relative value between sectors, ratings, and
  maturities.
- **Inflation trades**: breakeven inflation, TIPS vs. nominals.
- **Mortage-backed securities (MBS)**: prepayment risk, extension
  risk, convexity risk.
- **Emerging market debt**: sovereign spreads, currency risk,
  liquidity risk.

## 21.2 Yield Curve Trading

### 21.2.1 Steepeners and flatteners

- **Steepener**: long long-term bonds, short short-term bonds; profit
  when the yield curve steepens (long rates rise more than short rates).
- **Flattener**: long short-term bonds, short long-term bonds; profit
  when the yield curve flattens (long rates fall more than short rates).

### 21.2.2 Butterflies

Trade the curvature of the yield curve: long the wings (short and long
end), short the belly (intermediate). Profit when the curve steepens
at the ends and flattens in the middle.

## 21.3 Credit Trading

### 21.3.1 CDS-bond basis

The CDS-bond basis is the difference between CDS spreads and bond
spreads. When the basis is wide (CDS > bond), buy bonds and sell CDS;
when narrow (CDS < bond), sell bonds and buy CDS.

### 21.3.2 Curve trades

Trade the credit curve: long short-dated credit, short long-dated
credit (or vice versa) based on views on credit conditions.

### 21.3.3 Curve steepeners and flatteners

Trade the steepness of the credit curve: long steep curves, short
flat curves based on views on credit conditions.

## 21.4 References

- Fabozzi, *Bond Markets, Analysis, and Strategies*, Pearson, 2012.
- Tuckman & Serrat, *Fixed Income Securities: Tools for Today's Markets*,
  Wiley, 2012.
- Choudhry, *The Bond and Money Markets*, Pearson, 2010.
