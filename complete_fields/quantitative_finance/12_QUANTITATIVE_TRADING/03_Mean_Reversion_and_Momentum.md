---
title: "03 — Mean Reversion and Momentum Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/03_Mean_Reversion_and_Momentum.md
document_type: document
last_reviewed: 2026-11-30
---
# 03 — Mean Reversion and Momentum Strategies

## 3.1 The Two Great Anomalies

Mean reversion and momentum are the two most robust anomalies in financial
markets — they are opposite sides of the same coin. Mean reversion says
prices that have moved too far will come back; momentum says prices that
have moved will keep moving. Both are empirically documented across asset
classes, time periods, and markets, yet they appear contradictory.

The resolution: mean reversion dominates at short horizons (days to weeks)
while momentum dominates at medium horizons (months to years). At the
shortest horizons (minutes to hours), microstructure effects (bid-ask
bounce, order flow) create apparent mean reversion that is actually
measurement noise.

## 3.2 Mean Reversion

### 3.2.1 The theory

Mean reversion arises from:

- **Liquidity provision**: market makers buy when prices fall and sell
  when prices rise, providing liquidity and earning the spread; their
  activity pushes prices back toward equilibrium.
- **Overreaction**: investors overreact to news, causing prices to
  overshoot; as the overreaction corrects, prices revert.
- **Arbitrage**: when prices diverge from fundamentals, arbitrageurs
  trade against the divergence, pushing prices back.

### 3.2.2 Implementation

The standard mean-reversion strategy:

1. **Signal**: compute the deviation of price from its mean (e.g.,
   z-score of returns over a lookback period).
2. **Entry**: when the z-score exceeds a threshold (e.g., |z| > 2),
   bet on reversion — go long if price is below mean, short if above.
3. **Exit**: when the z-score returns to zero or a profit target is
   reached.
4. **Stop-loss**: exit if the deviation widens further (the mean has
   shifted or the thesis is wrong).

### 3.2.3 Mean reversion in different assets

- **Equities**: short-term mean reversion (daily to weekly) is strong;
  monthly mean reversion is weaker; annual mean reversion is absent
  (momentum dominates).
- **Fixed income**: yield changes are mean-reverting; spreads are
  mean-reverting; prices are not (they trend with rates).
- **Commodities**: spot prices are mean-reverting at long horizons;
  futures prices are not (they reflect expectations).
- **Currencies**: PPP deviations are mean-reverting at very long
  horizons (years); short-term FX is closer to a random walk.
- **Crypto**: extreme mean reversion at short horizons; high volatility
  creates large deviations that revert quickly.

## 3.3 Momentum

### 3.3.1 The theory

Momentum arises from:

- **Underreaction**: investors are slow to update beliefs in response
  to new information; prices drift in the direction of the news.
- **Herding**: investors follow trends, amplifying price movements.
- **Feedback trading**: price movements themselves generate trading
  signals (technical analysis) that reinforce the trend.
- **Risk-based**: momentum may compensate for crash risk — momentum
  crashes occur when trends reverse sharply.

### 3.3.2 Implementation

The standard momentum strategy:

1. **Signal**: compute past returns over a formation period (e.g.,
   12 months, skipping the most recent month to avoid short-term
   reversal).
2. **Ranking**: rank assets by past return; go long top-ranked, short
   bottom-ranked (cross-sectional) or go long/flat based on sign of
   past return (time-series).
3. **Holding period**: hold for a formation period (e.g., 12 months)
   or until the signal reverses.
4. **Rebalancing**: rebalance periodically (monthly or quarterly) as
   rankings change.

### 3.3.3 Momentum crashes

Momentum is subject to sharp reversals — "momentum crashes" — when
trends reverse suddenly. The most famous was March 2009, when the
post-crisis rebound caused momentum to lose 40%+ in weeks. Momentum
crashes occur because (i) the strategy is short-term contrarian after
crashes (it has been shorting losers that are now rallying), and
(ii) volatility spikes cause the strategy to deleverage at the worst
time. Risk management requires crash protection: volatility scaling,
trend filters, or crisis hedges.

## 3.4 Combining Mean Reversion and Momentum

The two anomalies can be combined:

- **Time-series**: use momentum at medium horizons (months) and mean
  reversion at short horizons (days) — buy strength, sell weakness
  at different frequencies.
- **Cross-sectional**: use momentum for ranking but mean reversion for
  entry timing — wait for a pullback in a strong stock before buying.
- **Regime-dependent**: use momentum in trending markets, mean reversion
  in range-bound markets; identify the regime using volatility or
  trend indicators.

## 3.5 References

- Jegadeesh & Titman, "Returns to buying winners and selling losers",
  *Journal of Finance* 48(1), 1993.
- Lo & MacKinlay, "When are contrarian profits due to stock market
  overreaction?", *Review of Financial Studies* 3(2), 1990.
- De Bondt & Thaler, "Does the stock market overreact?", *Journal of
  Finance* 40(3), 1985.
- Moskowitz, Ooi, Pedersen, "Time series momentum", *Journal of
  Financial Economics* 104(2), 2012.
- Daniel & Moskowitz, "Momentum crashes", *Journal of Financial
  Economics* 122(2), 2016.
