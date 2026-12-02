---
title: "11 — Event-Driven Quantitative Strategies"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/12_QUANTITATIVE_TRADING/11_Event_Driven_Strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# 11 — Event-Driven Quantitative Strategies

## 11.1 The Event-Driven Paradigm

Event-driven strategies exploit predictable price patterns around
corporate events: earnings announcements, mergers and acquisitions,
dividends, index rebalancing, analyst revisions, and regulatory
actions. The key insight: events create information asymmetry and
predictable price movements that can be exploited systematically.

### 11.1.1 Earnings announcements

Earnings announcements are the most studied event. The **post-earnings-
announcement drift (PEAD)** — the tendency for stocks to continue
drifting in the direction of earnings surprises for weeks or months —
is one of the most robust anomalies in finance. Bernard & Thomas
(1989) documented that stocks with positive earnings surprises
outperform for 60 days; negative surprises underperform.

### 11.1.2 Implementation

- **Signal**: earnings surprise = actual earnings - expected earnings
  (analyst consensus); standardized by the standard deviation of
  surprises.
- **Entry**: go long stocks with positive surprises, short stocks with
  negative surprises; hold for 30–60 days.
- **Risk management**: earnings announcements increase volatility;
  position sizing must account for event risk.

## 11.2 Merger Arbitrage

Merger arbitrage exploits the spread between the target company's
current price and the merger offer price. When a merger is announced,
the target's price jumps to near the offer price but typically trades
at a discount reflecting deal-break risk and time to closing.

### 11.2.1 The strategy

- **Long target**: buy the target company's stock at the discounted
  price; profit when the deal closes at the offer price.
- **Short acquirer** (optional): short the acquirer's stock to hedge
  market risk and profit from acquirer underperformance.
- **Risk**: deal breaks (regulatory, financing, shareholder rejection);
  the spread widens and the position loses.

### 11.2.2 Return characteristics

Merger arb typically earns 3–8% annually with low volatility and low
correlation to equities — a market-neutral strategy. Returns are
distributed evenly across deals; a single deal break can cause a
10–20% loss on that position.

## 11.3 Index Rebalancing

Index rebalancing creates predictable price pressures:

- **Additions**: stocks added to an index must be bought by index
  funds, creating buying pressure and price increases.
- **Deletions**: stocks removed from an index must be sold by index
  funds, creating selling pressure and price decreases.
- **Reconstitution**: annual rebalancing of major indices (S&P 500,
  Russell 2000) creates predictable flows.

### 11.3.1 Implementation

- **Front-run additions**: buy stocks likely to be added before the
  announcement; sell after the announcement when price has risen.
- **Front-run deletions**: short stocks likely to be removed before
  the announcement; cover after the announcement when price has fallen.
- **Risk**: the announcement date is uncertain; front-running is
  risky if the prediction is wrong.

## 11.4 Dividend Strategies

Dividend-related events create predictable patterns:

- **Dividend capture**: buy stocks before ex-dividend date to capture
  the dividend; sell after ex-dividend date. The strategy is not
  profitable because the stock price drops by the dividend amount.
- **Dividend growth**: stocks that consistently increase dividends
  tend to outperform; dividend growth is a quality signal.
- **Special dividends**: one-time dividends often signal undervaluation
  or impending acquisition.

## 11.5 Analyst Revisions

Analyst upgrades and downgrades create predictable price movements:

- **Upgrades**: stocks upgraded by analysts tend to outperform for
  days to weeks as the market digests the new information.
- **Downgrades**: stocks downgraded tend to underperform.
- **Consensus changes**: changes in analyst consensus estimates
  (earnings, revenue) predict future returns.

### 11.5.1 Implementation

- **Signal**: analyst recommendation changes, earnings estimate
  revisions, price target changes.
- **Entry**: go long upgraded stocks, short downgraded stocks;
  hold for days to weeks.
- **Risk**: analyst revisions are often anticipated; the price
  move may occur before the revision is public.

## 11.6 References

- Bernard & Thomas, "Post-earnings-announcement drift: delayed price
  response or risk premium?", *Journal of Accounting Research* 27,
  1989.
- Mitchell & Pulvino, "Characteristics of risk and return in risk
  arbitrage", *Journal of Finance* 56(6), 2001.
- Beneish, "Predicting financial distress of companies: revisiting the
  Z-score and ZETA models", *Journal of Accounting Research* 17(1),
  1999.
- Womack, "Do brokerage analysts' recommendations have investment
  value?", *Journal of Finance* 51(1), 1996.
