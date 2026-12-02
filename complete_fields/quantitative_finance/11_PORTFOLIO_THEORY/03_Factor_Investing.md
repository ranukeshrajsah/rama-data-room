---
title: "03 — Factor Investing: Theory, Construction, and Implementation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/03_Factor_Investing.md
document_type: document
last_reviewed: 2026-11-30
---
# 03 — Factor Investing: Theory, Construction, and Implementation

## 3.1 From Assets to Factors

Traditional portfolio theory treats assets as the unit of analysis: you hold
stocks, bonds, and cash, and optimize weights across them. Factor investing
inverts this: you hold *exposures to systematic risk premia* — value, momentum,
quality, low volatility, size — rather than assets per se. A portfolio might
be long high-value stocks and short low-value stocks (a value factor), or
long quality stocks and short junk (a quality factor), regardless of which
specific companies are involved.

The intellectual foundation is the **Arbitrage Pricing Theory (APT)** of
Ross (1976), which generalizes the CAPM: expected returns are linear in
exposures to systematic factors, and only systematic (non-diversifiable)
risk is compensated. The CAPM is the special case with one factor (the
market); APT allows multiple factors. Empirically, the Fama-French three-
factor model (market, size SMB, value HML) and five-factor model (adding
profitability RMW and investment CMA) established that size and value
premia exist beyond the market factor; subsequent research added momentum
(Jegadeesh & Titman 1993), profitability/quality (Novy-Marx 2013,
Fama-French 2015), low volatility (Baker-Bradley-Wurgler 2011), and
short-term reversal.

## 3.2 The Canonical Equity Factors

### 3.2.1 Value

**Definition**: buy stocks that are cheap relative to fundamentals, sell
expensive ones. Common metrics: book-to-market (Fama-French HML),
earnings-to-price, cash-flow-to-price, dividend yield, enterprise-value-to-
EBITDA.

**Theory**: value compensates for distress risk (cheap stocks are cheap
because they may be value traps) and behavioral biases (investors
extrapolate recent performance and overpay for glamour stocks).

**Empirics**: value has delivered a positive premium over long horizons
but with deep, protracted drawdowns — the 2010s saw value underperform
growth for nearly a decade, testing investor patience. The factor is
cyclical: it performs well in rising-rate, inflationary regimes and
poorly in low-rate, growth-oriented regimes.

### 3.2.2 Momentum

**Definition**: buy recent winners, sell recent losers. Standard
implementation: 12-month formation period skipping the most recent month
(to avoid short-term reversal), ranked by past return; long top decile,
short bottom decile, or long-only tilt.

**Theory**: momentum reflects underreaction to news (investors are slow
to update beliefs) and herding/feedback trading. It is one of the most
robust anomalies in finance — present across asset classes (equities,
bonds, commodities, currencies) and markets globally.

**Empirics**: momentum crashes occur after market rebounds — when losers
suddenly rally and winners fall, the factor experiences sharp reversals
(e.g., 2009, 2020). Risk management requires crash protection (e.g.,
volatility scaling, trend filters).

### 3.2.3 Quality / Profitability

**Definition**: buy profitable, stable, well-managed companies; sell
unprofitable, volatile, distressed ones. Metrics: return on equity,
gross profitability (Novy-Marx), accruals (low accruals = higher quality),
leverage, earnings stability.

**Theory**: quality compensates for lower risk (investors pay a premium
for safety) or reflects limits to arbitrage (hard-to-value quality
differences). Fama-French added profitability (RMW) and investment (CMA)
to their model in 2015, bringing the factor count to five.

**Empirics**: quality has been robust globally and has low correlation
to value and momentum — a valuable diversifier. It performs well in
down markets and poorly in speculative rallies.

### 3.2.4 Low Volatility / Low Beta

**Definition**: buy low-volatility or low-beta stocks, sell high-volatility
or high-beta stocks. Metrics: 60-day realized volatility, beta to market,
idiosyncratic volatility (Ang et al. 2006).

**Theory**: the "low-vol anomaly" — low-vol stocks have higher risk-
adjusted returns than high-vol stocks, contradicting CAPM's prediction
that higher beta should earn higher returns. Explanations: leverage
constraints (investors can't lever low-vol stocks enough), lottery
preferences (investors overpay for high-vol "lottery" stocks), and
benchmark-driven agency problems.

**Empirics**: low-vol has been one of the most persistent anomalies,
especially strong in the US and internationally. It underperforms in
strong bull markets (when high-beta leads) but outperforms in crises and
sideways markets.

### 3.2.5 Size

**Definition**: buy small-cap stocks, sell large-cap stocks. The SMB
(small minus big) factor of Fama-French.

**Theory**: small firms are riskier (higher failure risk, less
information, higher transaction costs) and should earn higher returns.
However, the size premium has been weak or absent in recent decades —
small caps have underperformed large caps since the 1980s, leading some
to declare the factor dead.

**Empirics**: size is the weakest of the canonical factors; it works in
some periods and markets but is not reliable enough for standalone
strategies. It is often used as a secondary tilt rather than a primary
factor.

## 3.3 Factor Construction and Implementation

### 3.3.1 Long-short vs. long-only

Academic factor returns are typically long-short (long top quintile, short
bottom quintile), capturing the pure factor premium. Practical
implementation is often long-only (overweight top quintile, underweight
bottom) because shorting is costly, limited, and may violate mandate
constraints. Long-only implementations capture a fraction of the premium
but are more feasible for mutual funds and pension plans.

### 3.3.2 Weighting schemes

- **Equal-weighted**: each stock in the quintile gets equal weight;
  simple, but concentrates in small caps.
- **Cap-weighted**: weight by market cap; more realistic for investable
  implementations, less exposure to the smallest stocks.
- **Factor-weighted**: weight by factor exposure (e.g., book-to-market);
  tilts toward the most extreme factor values.
- **Risk-weighted**: weight inversely by volatility; reduces concentration
  in high-vol names.

### 3.3.3 Rebalancing and turnover

Factors require periodic rebalancing as rankings change. Momentum needs
monthly rebalancing (the formation period slides); value rebalances
annually or semi-annually (fundamentals change slowly); quality and
low-vol rebalance quarterly. Turnover is a major cost: momentum can have
100%+ annual turnover, value <20%. Transaction costs and tax implications
must be factored into net-of-cost factor returns.

### 3.3.4 Crowding and capacity

Popular factors attract capital, reducing their premia (the "factor
zoo" problem). Momentum and value are among the most crowded; low-vol
and quality are less so. Capacity is limited by the liquidity of the
underlying stocks — a $10B momentum fund cannot fully implement the
academic strategy without moving prices.

## 3.4 Multi-Factor Portfolios

The practical application is combining factors to diversify factor risk.
A multi-factor portfolio might allocate:

- 30% value, 30% momentum, 20% quality, 20% low-vol (equal risk
  contribution)
- Or optimize weights to maximize Sharpe ratio subject to constraints
- Or use risk parity across factors (equal risk contribution)

The key is that factor correlations are low or negative — value and
momentum are negatively correlated (value buys losers, momentum buys
winners), quality and low-vol are positively correlated (both favor
safe stocks). Combining them reduces portfolio volatility and improves
risk-adjusted returns.

## 3.5 Smart Beta and Factor ETFs

The commercial implementation of factor investing is "smart beta" —
ETFs and mutual funds that provide systematic factor exposure at low
cost. Examples: iShares MSCI USA Value Factor ETF (IVE), iShares
Momentum Factor ETF (MTUM), iShares Edge MSCI Min Vol USA ETF (USMV).

Smart beta products vary in construction (long-only vs. long-short,
cap-weighted vs. equal-weighted, rebalancing frequency) and in fees
(0.15%–0.75% annually). They democratized factor investing but introduced
new issues: closet indexing (products that claim factor exposure but
track the market closely), factor timing (investors chasing recent
factor performance), and fee compression (as more products launch,
fees decline but so do returns).

## 3.6 Factor Timing and Timing Risks

Factors exhibit cyclical performance — value underperforms in growth
regimes, momentum crashes after rebounds, low-vol lags in bull markets.
This tempts factor timing: rotate between factors based on recent
performance or macro conditions. However, factor timing is extremely
difficult because (i) factor premia are noisy, (ii) timing signals are
weak, and (iii) transaction costs erode returns. The evidence on factor
timing is mixed; most successful implementations use static allocations
with rebalancing, not active timing.

## 3.7 References

- Fama & French, "Common risk factors in the returns on stocks and
  bonds", *Journal of Financial Economics* 33(1), 1993.
- Fama & French, "A five-factor asset pricing model", *Journal of
  Financial Economics* 116(1), 2015.
- Jegadeesh & Titman, "Returns to buying winners and selling losers",
  *Journal of Finance* 48(1), 1993.
- Novy-Marx, "The other side of value: the gross profitability premium",
  *Journal of Financial Economics* 108(1), 2013.
- Baker, Bradley, Wurgler, "Benchmarks as limits to arbitrage:
  understanding the low-volatility anomaly", *Financial Analysts
  Journal* 67(1), 2011.
- Ang, Hodrick, Xing, Zhang, "The cross-section of volatility and
  expected returns", *Journal of Finance* 61(1), 2006.
- Asness, Frazzini, Pedersen, "Quality minus junk", *Review of
  Accounting Studies* 24(1), 2019.
