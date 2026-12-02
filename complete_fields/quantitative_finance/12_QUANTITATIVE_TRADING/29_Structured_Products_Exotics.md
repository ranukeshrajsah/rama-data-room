---
title: "29 — Quantitative Strategies for Structured Products and Exotics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/29_Structured_Products_Exotics.md
document_type: document
last_reviewed: 2026-11-30
---
# 29 — Quantitative Strategies for Structured Products and Exotics

## 29.1 Structured Products Overview

Structured products are customized derivatives that combine options,
swaps, and other instruments to create specific payoff profiles. They
are typically sold to retail and institutional investors seeking
asymmetric payoffs or enhanced yield.

### 29.1.1 Types of structured products

- **Principal-protected notes**: notes that guarantee return of
  principal at maturity while offering upside participation.
- **Yield enhancement notes**: notes that offer enhanced yield in
  exchange for capped upside or increased downside risk.
- **Autocallables**: notes that redeem early if the underlying asset
  stays above a barrier; offer high coupons but risk of early
  termination.
- **Accumulator decumulators**: contracts that accumulate or decumulate
  exposure to an underlying asset at predetermined prices.
- **Snowballs**: autocallable structures with downside participation.

### 29.1.2 Pricing and risk

Structured products are priced using derivatives models; their value
depends on: (i) underlying asset price, (ii) volatility, (iii) interest
rates, (iv) dividends, and (v) correlation (for multi-asset products).
The issuer's margin is the difference between the product's fair value
and its offer price.

## 29.2 Exotic Options

### 29.2.1 Barrier options

Options that activate or deactivate based on whether the underlying
price crosses a barrier. Types: knock-in, knock-out, up-and-in,
up-and-out, down-and-in, down-and-out.

### 29.2.2 Asian options

Options whose payoff depends on the average price of the underlying
over a period, rather than the terminal price. They are cheaper than
vanilla options and used for hedging average-price exposures.

### 29.2.3 Lookback options

Options whose payoff depends on the maximum or minimum price of the
underlying over the option's life. They provide the best or worst
possible execution price.

### 29.2.4 Digital options

Options that pay a fixed amount if a condition is met (e.g., price
above strike at expiry). They are used for binary bets and hedging
specific scenarios.

## 29.3 Quantitative Strategies

### 29.3.1 Structured product arbitrage

Exploit mispricing between structured products and their components
(e.g., an autocallable can be replicated with options and bonds).

### 29.3.2 Exotic option trading

Trade exotic options based on views on volatility, correlation, or
path-dependence. Requires sophisticated models and risk management.

### 29.3.3 Dispersion trading

Trade the difference between index correlation and single-stock
correlation; profit when correlations change.

## 29.4 References

- Hull, *Options, Futures, and Other Derivatives*, Pearson, 2018.
- Gatheral, *The Volatility Surface: A Practitioner's Guide*, Wiley,
  2006.
- Lipton, *Mathematical Methods for Foreign Exchange*, World Scientific,
  2001.
- Wystup, *FX Options and Structured Products*, Wiley, 2006.
