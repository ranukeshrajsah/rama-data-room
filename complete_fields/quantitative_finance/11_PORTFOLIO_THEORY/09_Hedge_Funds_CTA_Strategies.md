---
title: "09 — Hedge Funds, CTA Strategies, and Alternative Investment Structures"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/09_Hedge_Funds_CTA_Strategies.md
document_type: document
last_reviewed: 2026-11-30
---
# 09 — Hedge Funds, CTA Strategies, and Alternative Investment Structures

## 9.1 The Hedge Fund Landscape

Hedge funds are private investment partnerships that use a wide range of
strategies — long/short equity, event-driven, global macro, relative
value, quantitative — to generate absolute returns uncorrelated with
traditional markets. They differ from mutual funds in several key ways:

- **Structure**: typically organized as limited partnerships or LLCs
  with a general partner (manager) and limited partners (investors).
- **Fees**: "2 and 20" — 2% management fee on assets plus 20% performance
  fee on profits (above a high-water mark).
- **Liquidity**: less liquid than mutual funds — lock-ups (1–3 years),
  gates (limits on redemptions), and longer notice periods (30–90 days).
- **Regulation**: lighter than mutual funds; most hedge funds are exempt
  from registration under the Investment Company Act of 1940.
- **Strategies**: broader range, including shorting, leverage, derivatives,
  and illiquid assets.

The hedge fund industry grew from ~$50B in 1990 to ~$4T by 2020, driven
by institutional demand for diversification and absolute return. The
2008 crisis exposed structural weaknesses (liquidity mismatches, leverage,
counterparty risk) but the industry recovered and continued growing.

## 9.2 Major Hedge Fund Strategies

### 9.2.1 Long/short equity

The largest strategy category. Managers go long undervalued stocks and
short overvalued stocks, aiming to profit from relative price movements
while hedging market risk. Returns come from security selection (alpha)
rather than market exposure (beta). Sub-strategies include:

- **Value**: long cheap stocks, short expensive stocks.
- **Growth**: long high-growth stocks, short low-growth stocks.
- **Momentum**: long winners, short losers.
- **Quality**: long high-quality stocks, short low-quality stocks.

### 9.2.2 Event-driven

Focus on corporate events: mergers and acquisitions (merger arbitrage),
distressed debt, restructurings, spin-offs, and special situations.
Returns come from the resolution of uncertainty around the event.
Merger arb is market-neutral (long target, short acquirer) and earns a
spread for bearing deal-break risk.

### 9.2.3 Global macro

Discretionary or systematic bets on macroeconomic trends: currencies,
interest rates, commodities, equity indices. Managers use futures,
forwards, and options to express views on economic growth, inflation,
monetary policy, and geopolitical events. Global macro is the most
concentrated and leveraged strategy — positions can be large and
conviction-driven.

### 9.2.4 Relative value

Exploit pricing inefficiencies between related instruments: convertible
arbitrage (long convertible bond, short stock), capital structure arbitrage
(long senior debt, short junior debt or equity), pairs trading, and
statistical arbitrage. Returns come from convergence of mispriced
relationships.

### 9.2.5 Quantitative / systematic

Systematic strategies using quantitative models: factor investing,
statistical arbitrage, market making, high-frequency trading, and
machine-learning-based signals. These strategies are typically
capital-intensive, low-margin, and highly competitive.

## 9.3 Commodity Trading Advisors (CTAs)

CTAs are a subset of hedge funds that specialize in **trend following**
— buying assets that are rising and selling assets that are falling,
across futures markets (equities, bonds, currencies, commodities). They
are systematic, rules-based, and typically use medium-term trends
(weeks to months).

### 9.3.1 How CTAs work

The core signal is time-series momentum: for each asset, compute the
past return over a lookback period (e.g., 12 months); if positive, go
long; if negative, go short. Position size is proportional to the signal
strength and inversely proportional to volatility. The strategy is
implemented across dozens of futures markets simultaneously, providing
diversification.

### 9.3.2 CTA performance characteristics

- **Low correlation to equities**: CTAs are often negatively correlated
  with equities in crises (they profit from trends, which are often
  downward in crashes).
- **Crisis alpha**: CTAs tend to perform well in sustained trends
  (2008, 2020) and poorly in choppy, mean-reverting markets.
- **Volatility**: moderate volatility (~10–15%) with Sharpe ratios of
  0.5–0.8 over long horizons.
- **Capacity**: limited by the liquidity of futures markets; the largest
  CTAs manage $10–50B.

### 9.3.3 CTA indices and replication

The SG Trend Index and Barclay CTA Index track CTA performance. Replication
strategies (e.g., AQR's "Managed Futures" ETF, KMLM) offer CTA-like
exposure at lower cost but with lower returns and higher correlation to
equities.

## 9.4 Fund of Funds and Multi-Strategy

**Fund of funds** invest in multiple hedge funds, providing diversification
and access to managers that are closed to new investors. They charge an
additional layer of fees (1% management + 10% performance on top of the
underlying funds' fees), creating a "fee drag" that has led to their
decline.

**Multi-strategy funds** (e.g., Citadel, Millennium, Point72) run multiple
strategies under one roof, sharing infrastructure and risk management.
They offer better fee efficiency than fund of funds and greater control
over risk, but are capacity-constrained and highly competitive.

## 9.5 Fee Structures and Alignment

The "2 and 20" fee structure has been criticized for poor alignment:
the 2% management fee is charged regardless of performance, and the 20%
performance fee is often calculated on gross profits without deducting
the management fee or adjusting for risk. Alternatives:

- **1% management + 15% performance**: lower fees, better alignment.
- **Management fee offset**: performance fee calculated net of management
  fee.
- **High-water mark**: performance fee only on profits above the previous
  high, preventing fees on recovered losses.
- **Hurdle rate**: performance fee only on returns above a benchmark
  (e.g., SOFR + 5%).
- **Clawback**: return of performance fees if subsequent losses erase
  prior gains.

The trend is toward lower fees and better alignment, driven by investor
pressure and the rise of lower-cost alternatives (smart beta, liquid
alternatives).

## 9.6 Liquidity, Leverage, and Risk Management

Hedge funds use leverage to amplify returns — typically 2–6× gross
leverage, sometimes higher for relative-value strategies. Leverage is
provided by prime brokers (margin lending), repo markets (securities
lending), and derivatives (futures, swaps). The risks:

- **Margin calls**: rising volatility triggers margin increases; if the
  fund cannot meet them, forced liquidation ensues.
- **Crowding**: popular trades become crowded; when they unwind, losses
  are amplified.
- **Liquidity mismatch**: funds promise quarterly liquidity but hold
  illiquid assets; gates and side pockets are the contractual solution.
- **Counterparty risk**: prime brokers can fail (Lehman 2008); collateral
  is at risk.

## 9.7 References

- Ineichen, *The Search for Alpha: Investors' Guide to Hedge Funds*,
  Wiley, 2005.
- Getmansky, Lo, Makarov, "An econometric model of serial correlation
  and illiquidity in hedge fund returns", *Journal of Financial
  Economics* 74(3), 2004.
- Fung & Hsieh, "The risk in hedge fund strategies: theory and evidence
  from trend followers", *Review of Financial Studies* 14(2), 2001.
- AQR Capital Management, "A century of evidence on trend-following
  investing", 2013.
- HFR, "Global Hedge Fund Industry Report", annual.
