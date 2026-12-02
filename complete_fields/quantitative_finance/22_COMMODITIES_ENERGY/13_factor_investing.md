---
title: "22.13 — Commodity Factor Investing and Systematic Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/22_COMMODITIES_ENERGY/13_factor_investing.md
document_type: document
last_reviewed: 2026-11-30
---
# 22.13 — Commodity Factor Investing and Systematic Strategies

## 1. Commodities as an Asset Class

Commodities occupy a distinct position in portfolio theory: they are real
assets with zero expected cash flows (unlike equities), positive
inflation-beta (unlike nominal bonds), and low correlation with both
equities and bonds. These properties make them attractive for
inflation-hedging and diversification — but only if accessed efficiently.
This chapter develops commodity factor models, the evidence on commodity
risk premia, and systematic strategies for harvesting them.



## 2. The Commodity Risk Premium

### 2.1 Theory

The **commodity risk premium** is the excess return of futures-based
commodity investments over collateral (T-bill) returns. Two theoretical
views:

- **Hedging pressure theory (Keynes 1930, Working):** Producers hedge by
  selling futures (short pressure); speculators demand a premium for
  absorbing this risk → positive expected returns for long commodity
  futures. The premium is compensation for bearing price risk.
- **Storage theory:** Backwardation reflects convenience yield; roll
  yield harvesting captures the convenience yield as return.

### 2.2 Empirical evidence

Gorton & Rouwenhorst (2006) document that an equally-weighted commodity
futures index earned ~11% annual excess returns (1959–2004) with
correlation ~0.0 to stocks and bonds — comparable to equity returns with
far lower correlation. Subsequent research (Erb & Harvey 2006) tempers
this: much of the return was roll yield and collateral return, and
post-2004 performance has been weaker (~3% annualized for GSCI).

## 3. Commodity Factors

### 3.1 Momentum

Commodity momentum (Moskowitz, Ooi, Pedersen 2012) is one of the most
robust factor premiums:

- **Signal:** 12-month return, skipping the most recent month.
- **Portfolio:** Long winners, short losers, diversified across sectors.
- **Performance:** ~10% annualized excess returns historically; crashes
  during commodity reversals (2008, 2020).

### 3.2 Carry / Roll yield

The **carry factor** — return from term structure position — is the
strongest commodity factor:

- **Signal:** Backwardation (near > far) → long; contango → short.
- **Mechanism:** Harvest convenience yield / avoid storage costs.
- **Performance:** Positive historically; crashes when curves flip
  (2008 backwardation→contango whipsaw).

### 3.3 Value / Basis

Commodity value signals — spot relative to historical average, or
futures curve slope relative to history — have weaker evidence but
complement momentum and carry.

### 3.4 Low volatility / quality

Low-volatility commodity sectors (precious metals, some agriculture)
have delivered better risk-adjusted returns — consistent with the
general low-vol anomaly.

## 4. Factor Timing and Crisis Alpha

Commodities are notable for **crisis alpha**: they tend to perform well
during equity/bond crises driven by inflation or supply shocks:

- **1970s:** Oil shock → commodities + equities down, commodities up.
- **2008:** Initial crash (all assets down) then commodity rebound.
- **2021–22:** Energy surge during inflation → commodities +20–50%.

The inflation-hedging property is the strongest argument for strategic
commodity allocation (5–15% of portfolio).

## 5. Systematic Implementation

### 5.1 Portfolio construction

Typical systematic commodity program:

- **Universe:** 20–40 liquid commodity futures across energy,
  agriculture, metals.
- **Signals:** Momentum (12-1), carry (roll yield), value (spot vs MA).
- **Weighting:** Inverse-volatility, sector-neutral.
- **Rebalancing:** Monthly.
- **Leverage:** 1–3× via futures margin.

### 5.2 Implementation costs

- **Transaction costs:** ~1–5 bp per side for liquid futures; higher for
  less liquid (softs, minor metals).
- **Roll costs:** Captured in carry signal; execution timing matters.
- **Management fees:** 1–2% for active commodity funds.

### 5.3 Vehicle selection

- **Managed futures funds (CTAs):** Trend-following across all asset
  classes including commodities; ~$300B AUM.
- **Commodity index ETFs:** Passive GSCI/BCOM exposure; suffers roll drag.
- **Enhanced index funds:** Optimized roll strategies (e.g., Optimum Yield).
- **Dedicated commodity funds:** Active commodity-only strategies.

## 6. Worked Example: Momentum-Carry Commodity Portfolio

**Universe:** 10 commodities (WTI, Brent, natgas, gold, silver, copper,
corn, wheat, soybeans, coffee).

**Signals (monthly):**

- Momentum: 12-month return, skip last month.
- Carry: annualized roll yield (backwardation positive).
- Composite: 50% momentum + 50% carry z-scores.

**Weights:** Top 5 commodities long, bottom 5 short, inverse-vol sized.

**Performance attribution (illustrative 2022):**

- Long energy (momentum + carry): +40%.
- Short precious metals (negative momentum): -5%.
- Long agriculture (carry): +10%.
- **Portfolio:** ~+18% net of costs.

## 7. Risks and Limitations

- **Crash risk:** Momentum crashes when trends reverse sharply.
- **Crowding:** Popular factors can unwind together.
- **Structural change:** Shale revolution, energy transition alter
  commodity dynamics.
- **Roll yield regime dependence:** Backwardation-dominated eras (2000s)
  favored carry; contango eras (2010s) hurt it.

## 8. Key References

- Gorton, G. and Rouwenhorst, K. G., "Facts and Fantasies about Commodity
  Futures," *Financial Analysts Journal* 62(2), 2006.
- Moskowitz, T. J., Ooi, Y. H., and Pedersen, L. H., "Time Series
  Momentum," *Journal of Financial Economics* 104(2), 2012.
- Erb, C. B. and Harvey, C. R., "The Strategic and Tactical Value of
  Commodity Futures," *Financial Analysts Journal* 62(2), 2006.
- Koijen, R. S. J., Moskowitz, T. J., Pedersen, L. H., and Vrugt, E. B.,
  "Carry," *Journal of Financial Economics* 127(2), 2018.
- Bhardwaj, G. and Janardanan, R., "Commodity Factor Investing," *Journal
  of Alternative Investments* 23(2), 2021.
