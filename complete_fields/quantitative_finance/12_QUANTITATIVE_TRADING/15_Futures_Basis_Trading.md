---
title: "15 — Futures and Basis Trading Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/15_Futures_Basis_Trading.md
document_type: document
last_reviewed: 2026-11-30
---
# 15 — Futures and Basis Trading Strategies

## 15.1 The Futures Market

Futures contracts are standardized agreements to buy or sell an asset
at a predetermined price on a future date. They are traded on exchanges
(CME, ICE, Eurex) and are the primary instrument for institutional
hedging and speculation.

### 15.1.1 Futures pricing

The futures price $F_t$ is related to the spot price $S_t$ by the
cost-of-carry relationship:

$$F_t = S_t e^{(r - q)T},$$

where $r$ is the risk-free rate, $q$ is the convenience yield (for
commodities) or dividend yield (for equities), and $T$ is time to
maturity. For financial futures (equity indices, bonds), $q$ is the
dividend or coupon yield; for commodities, $q$ is the convenience
yield.

### 15.1.2 The basis

The basis is the difference between the futures price and the spot
price: $B_t = F_t - S_t$. The basis converges to zero at maturity
(cost-of-carry → 0 as $T \to 0$). The basis can be positive (contango)
or negative (backwardation) depending on the cost of carry and market
conditions.

## 15.2 Basis Trading

Basis trading exploits mispricing between futures and spot:

- **Long basis**: buy spot, sell futures; profit when the basis
  narrows (converges to zero at maturity).
- **Short basis**: sell spot, buy futures; profit when the basis
  widens.

### 15.2.1 Cash-and-carry arbitrage

The classic basis trade: buy the spot asset, sell the futures contract,
and hold to maturity. At maturity, the futures price converges to the
spot price, locking in the basis as profit. This is risk-free if
financing costs are accurately estimated.

### 15.2.2 Reverse cash-and-carry

Sell the spot asset, buy the futures contract, and hold to maturity.
This profits when the basis widens; it requires borrowing the spot
asset (for equities) or selling from inventory (for commodities).

## 15.3 Calendar Spreads

Calendar spreads trade the term structure of futures:

- **Long calendar**: buy a longer-dated futures contract, sell a
  shorter-dated contract; profit when the longer-dated contract
  outperforms.
- **Short calendar**: sell a longer-dated contract, buy a shorter-
  dated contract; profit when the shorter-dated contract outperforms.

Calendar spreads are used to express views on the term structure of
cost of carry, convenience yield, or expected price changes.

## 15.4 Commodity Futures Strategies

### 15.4.1 Roll yield

Commodity futures are typically in contango (futures > spot) because
of storage costs and convenience yield. Rolling a long futures position
from a near-dated contract to a far-dated contract incurs a negative
roll yield (buy high, sell low). Conversely, short futures positions
in contango earn positive roll yield.

### 15.4.2 Roll yield strategies

- **Long spot, short futures**: buy the physical commodity, sell the
  futures; profit from contango (the futures price declines toward
  spot as maturity approaches).
- **Short spot, long futures**: sell the physical commodity, buy the
  futures; profit from backwardation (the futures price rises toward
  spot as maturity approaches).

### 15.4.3 Inventory and scarcity

Commodity prices are driven by inventory levels: low inventories →
high prices (backwardation); high inventories → low prices (contango).
Inventory data (EIA for oil, USDA for grains) provides signals for
futures trading.

## 15.5 References

- Hull, *Options, Futures, and Other Derivatives*, Pearson, 2018.
- Gorton & Rouwenhorst, "Facts and fantasies about commodity futures",
  *Financial Analysts Journal* 62(2), 2006.
- Erb & Harvey, "The strategic and tactical value of commodity futures",
  *Financial Analysts Journal* 62(2), 2006.
- Bakshi, Gao, Rossi, "Contract maturity and learning in commodity
  futures markets", *Journal of Finance* 74(2), 2019.
