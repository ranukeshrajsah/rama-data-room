---
title: "02 — Statistical Arbitrage and Pairs Trading"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/02_Statistical_Arbitrage_Pairs_Trading.md
document_type: document
last_reviewed: 2026-11-30
---
# 02 — Statistical Arbitrage and Pairs Trading

## 2.1 The Stat-Arb Paradigm

Statistical arbitrage ("stat-arb") is a market-neutral strategy that
exploits temporary mispricings between related securities. The core idea:
when two assets that should move together diverge, bet on their
convergence. Returns come from the convergence, not from market direction.

The strategy is inherently relative-value: long the underperformer, short
the outperformer, and profit when they converge. The challenge is
identifying genuine mispricings (which converge) vs. fundamental
divergences (which don't).

## 2.2 Pairs Trading: The Original Stat-Arb

Pairs trading, developed by Niederhoffer in the 1970s and formalized by
Gatev, Goetzmann & Rouwenhorst (2006), is the simplest stat-arb strategy.
The methodology:

1. **Pair selection**: identify two stocks that are historically
   correlated (same industry, similar business, or high historical
   correlation).
2. **Spread construction**: compute the price ratio or difference;
   the "spread" is the deviation from equilibrium.
3. **Entry**: when the spread deviates by more than $k$ standard
   deviations from its mean, go long the underperformer and short the
   outperformer.
4. **Exit**: when the spread reverts to its mean, close the position.

### 2.2.1 The distance method

The simplest spread measure is the price difference: $S_t = P_{1,t} -
P_{2,t}$. Entry when $|S_t - \bar{S}| > k\sigma_S$, exit when
$|S_t - \bar{S}| < \epsilon\sigma_S$.

### 2.2.2 The ratio method

The price ratio $S_t = P_{1,t}/P_{2,t}$ is often preferred because it
is scale-free. Log-ratio $\log(P_{1,t}/P_{2,t})$ is even better because
it makes the spread approximately stationary.

### 2.2.3 Cointegration vs. correlation

Correlation measures linear comovement but not stationarity. Two stocks
can be highly correlated but their spread can be non-stationary (a
random walk). **Cointegration** (Engle & Granger 1987) is the correct
framework: two series are cointegrated if a linear combination of them
is stationary. The spread $S_t = P_{1,t} - \beta P_{2,t}$ is stationary
when the stocks are cointegrated. Pairs trading requires cointegration,
not just correlation.

## 2.3 Statistical Arbitrage Beyond Pairs

Modern stat-arb extends pairs trading to:

- **Multi-asset stat-arb**: statistical relationships among dozens or
  hundreds of securities, not just pairs. Uses factor models, PCA, or
  machine learning to identify mispricings.
- **Cross-sectional stat-arb**: rank stocks by a signal (e.g., residual
  return from a factor model) and go long top-ranked, short bottom-
  ranked — essentially factor investing with a mean-reversion twist.
- **Time-series stat-arb**: exploit autocorrelation in individual
  securities or portfolios — buy after declines, sell after rallies.
- **Event-driven stat-arb**: exploit predictable price patterns around
  earnings, dividends, index rebalancing, and other events.

## 2.4 The Economics of Stat-Arb

### 2.4.1 Why mispricings exist

Stat-arb profits from temporary mispricings caused by:

- **Liquidity shocks**: large orders move prices temporarily; stat-arb
  provides liquidity and profits from the reversal.
- **Investor overreaction**: behavioral biases cause overreaction to
  news; prices revert as the market digests information.
- **Index rebalancing**: predictable flows from index funds create
  temporary price pressures.
- **Earnings announcements**: post-earnings-announcement drift (PEAD)
  creates predictable patterns.

### 2.4.2 Why mispricings are temporary

Stat-arb profits decay as:

- **Arbitrage capital increases**: more stat-arb capital → smaller
  mispricings.
- **Liquidity improves**: faster arbitrage → faster convergence.
- **Regulatory changes**: restrictions on shorting or leverage reduce
  stat-arb capacity.

The half-life of stat-arb opportunities is typically hours to days for
high-frequency strategies, weeks to months for pairs trading.

## 2.5 Implementation Challenges

### 2.5.1 Pair selection and stability

Pairs that were cointegrated historically may not remain so — the
relationship can break down due to fundamental changes (e.g., one company
acquires the other, or their businesses diverge). Robust pair selection
requires: (i) economic rationale for the relationship, (ii) out-of-sample
validation, and (iii) ongoing monitoring for breakdown.

### 2.5.2 Position sizing and risk management

Stat-arb is typically market-neutral (dollar-neutral or beta-neutral)
but not risk-neutral — the long and short legs can have different
volatilities, betas, and factor exposures. Position sizing must account
for: (i) the spread's volatility, (ii) the hedge ratio, (iii) the
correlation between legs, and (iv) the risk of divergence (the spread
widening instead of converging).

### 2.5.3 Transaction costs and capacity

Stat-arb is typically high-turnover — positions are opened and closed
over days to weeks. Transaction costs (spreads, commissions, market
impact) are a major drag. Capacity is limited by the liquidity of the
underlying securities; a $1B stat-arb fund cannot fully implement the
academic strategy without moving prices.

### 2.5.4 Crowding and convergence risk

Stat-arb is one of the most crowded strategies — many funds run similar
models. When a crowded trade unwinds (e.g., a major stat-arb fund
liquidates), the convergence can reverse, causing losses for all
participants. The 2007 quant quake (August 2007) was a canonical
example: a sudden unwind of quant equity strategies caused massive
losses across the industry.

## 2.6 References

- Gatev, Goetzmann, Rouwenhorst, "Pairs trading: performance of a
  relative-value arbitrage rule", *Review of Financial Studies* 19(3),
  2006.
- Engle & Granger, "Co-integration and error correction: representation,
  estimation, and testing", *Econometrica* 55(2), 1987.
- Gatev, "Pairs trading: the evolution of a strategy", *Journal of
  Alternative Investments* 11(1), 2008.
- Avellaneda & Lee, "Statistical arbitrage in the US equities market",
  *Quantitative Finance* 10(7), 2010.
- Khandani & Lo, "What happened to the quants in August 2007?",
  *Journal of Investment Management* 9(1), 2011.
