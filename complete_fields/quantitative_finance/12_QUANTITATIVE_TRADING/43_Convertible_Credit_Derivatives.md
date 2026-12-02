---
title: "46 — Quantitative Strategies for Convertible Bonds and Credit Derivatives"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/43_Convertible_Credit_Derivatives.md
document_type: document
last_reviewed: 2026-11-30
---
# 46 — Quantitative Strategies for Convertible Bonds and Credit Derivatives

## 46.1 Convertible Bonds

Convertible bonds are corporate bonds that can be converted into a
specified number of the issuer's common shares. They combine bond and
equity features: fixed income plus equity upside.

### 46.1.1 Convertible bond valuation

Convertible bonds are valued using models that account for: (i) bond
value (present value of cash flows), (ii) conversion option (equity
upside), and (iii) credit risk (default risk). The Black-Scholes model
is extended to include credit risk and early redemption features.

### 46.1.2 Convertible arbitrage

Convertible arbitrage exploits mispricing between the convertible
bond and its components (bond + call option). The strategy: long the
convertible bond, short the stock (or call option) to isolate the
bond component; profit when the bond is undervalued.

### 46.1.3 Convertible strategies

- **Long convertible**: buy undervalued convertibles; profit from
  upside participation with bond downside protection.
- **Short convertible**: sell overvalued convertibles; profit from
  downside protection with limited upside.
- **Convertible spreads**: long one convertible, short another;
  profit from relative value.

## 46.2 Credit Derivatives

### 46.2.1 Credit default swaps (CDS)

CDS are contracts where the protection buyer pays a premium and
receives payment if the reference entity defaults. They are used for
hedging credit risk and expressing views on credit quality.

### 46.2.2 CDS strategies

- **Long CDS**: buy CDS protection on a bond or entity; profit when
  credit spreads widen or default occurs.
- **Short CDS**: sell CDS protection on a bond or entity; profit when
  credit spreads tighten or no default occurs.
- **CDS basis**: trade the difference between CDS spreads and bond
  spreads.

### 46.2.3 Index CDS

Index CDS (CDX, iTraxx) provide exposure to a basket of credit
names; they are used for hedging and expressing views on credit
conditions.

## 46.3 References

- Hull, *Options, Futures, and Other Derivatives*, Pearson, 2018.
- O"Kane, *Modelling Single-name and Multi-name Credit Derivatives*,
  Wiley, 2008.
- Benhamou, "Convertible bonds: model, valuation, and strategies",
  *Journal of Derivatives* 12(2), 2004.
