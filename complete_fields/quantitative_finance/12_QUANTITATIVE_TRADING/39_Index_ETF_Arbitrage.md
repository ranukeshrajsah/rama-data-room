---
title: "42 — Quantitative Strategies for Index and ETF Arbitrage"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/39_Index_ETF_Arbitrage.md
document_type: index
last_reviewed: 2026-11-30
---
# 42 — Quantitative Strategies for Index and ETF Arbitrage

## 42.1 Index Arbitrage

Index arbitrage exploits mispricing between an index and its components.
When the index futures or ETF price deviates from the fair value of its
constituents, arbitrageurs trade the difference.

### 42.1.1 Futures index arbitrage

The futures price should equal the spot index value plus cost of carry.
When futures deviate from fair value, arbitrageurs trade:

- **Rich futures**: sell futures, buy the index (cash-and-carry).
- **Cheap futures**: buy futures, sell the index (reverse cash-and-
  carry).

### 42.1.2 ETF arbitrage

ETFs trade at premiums or discounts to their NAV (net asset value).
Arbitrageurs create or redeem ETF shares to exploit the mispricing:

- **Premium**: create new shares (buy underlying, deliver to issuer,
  receive ETF shares, sell ETF shares at premium).
- **Discount**: redeem ETF shares (buy ETF shares at discount,
  deliver to issuer, receive underlying, sell underlying at market).

## 42.2 ETF Strategies

### 42.2.1 ETF arbitrage

ETF arbitrage exploits premiums/discounts to NAV; typically requires
large capital and sophisticated infrastructure.

### 42.2.2 ETF pairs trading

Trade the spread between related ETFs (e.g., sector ETFs, country
ETFs); profit when the spread converges.

### 42.2.3 ETF momentum

ETFs exhibit momentum; trade ETFs based on past performance.

### 42.2.4 ETF volatility

ETFs exhibit volatility risk premium; sell ETF options to capture
the premium.

## 42.3 Index Rebalancing

Index rebalancing creates predictable price pressures:

- **Additions**: stocks added to an index must be bought by index
  funds, creating buying pressure.
- **Deletions**: stocks removed from an index must be sold by index
  funds, creating selling pressure.
- **Reconstitution**: annual rebalancing of major indices creates
  predictable flows.

### 42.3.1 Front-running rebalancing

Buy stocks likely to be added before the announcement; sell after
the announcement when price has risen. Sell stocks likely to be
removed before the announcement; cover after the announcement when
price has fallen.

## 42.4 References

- Madhavan, "Exchange-traded funds, market structure, and the flash
  crash", *Financial Analysts Journal* 68(4), 2012.
- Petajisto, "The index fund revolution", *Financial Analysts Journal*
  67(4), 2011.
- Israeli, Lee, Sridharan, "Is there a repurchase anomaly?", *Review
  of Financial Studies* 31(8), 2018.
